from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from decorators.role_required import admin_required, permission_required
from models import db, Usuario, Empresa, Producto
from forms.admin import UsuarioForm, EmpresaForm

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

@admin_bp.route('/dashboard')
@login_required
@admin_required
def dashboard():
    """Dashboard exclusivo para administradores"""
    # Estadísticas para admin
    total_usuarios = Usuario.query.filter_by(empresa_id=current_user.empresa_id).count()
    total_productos = Producto.query.filter_by(empresa_id=current_user.empresa_id).count()
    ventas_hoy = obtener_ventas_hoy(current_user.empresa_id)
    
    return render_template('admin/dashboard.html',
                         total_usuarios=total_usuarios,
                         total_productos=total_productos,
                         ventas_hoy=ventas_hoy)

@admin_bp.route('/usuarios')
@login_required
@permission_required('usuarios.ver')
def usuarios():
    """Gestión de usuarios (solo admin puede ver)"""
    usuarios_empresa = Usuario.query.filter_by(empresa_id=current_user.empresa_id).all()
    return render_template('admin/usuarios.html', usuarios=usuarios_empresa)

@admin_bp.route('/usuarios/nuevo', methods=['GET', 'POST'])
@login_required
@permission_required('usuarios.crear')
def nuevo_usuario():
    """Crear nuevo usuario (solo admin)"""
    form = UsuarioForm()
    
    if form.validate_on_submit():
        # Crear usuario con rol seleccionado
        usuario = Usuario(
            empresa_id=current_user.empresa_id,
            nombre=form.nombre.data,
            email=form.email.data,
            rol_id=form.rol_id.data
        )
        usuario.password = form.password.data
        
        db.session.add(usuario)
        db.session.commit()
        
        flash('Usuario creado exitosamente', 'success')
        return redirect(url_for('admin.usuarios'))
    
    return render_template('admin/nuevo_usuario.html', form=form)

@admin_bp.route('/usuarios/editar/<int:id>', methods=['GET', 'POST'])
@login_required
@permission_required('usuarios.editar')
def editar_usuario(id):
    """Editar usuario existente"""
    usuario = Usuario.query.get_or_404(id)
    
    # Verificar que pertenezca a la misma empresa
    if usuario.empresa_id != current_user.empresa_id:
        flash('No tienes permisos para editar este usuario', 'danger')
        return redirect(url_for('admin.usuarios'))
    
    form = UsuarioForm(obj=usuario)
    
    if form.validate_on_submit():
        usuario.nombre = form.nombre.data
        usuario.email = form.email.data
        usuario.rol_id = form.rol_id.data
        
        if form.password.data:
            usuario.password = form.password.data
        
        db.session.commit()
        flash('Usuario actualizado exitosamente', 'success')
        return redirect(url_for('admin.usuarios'))
    
    return render_template('admin/editar_usuario.html', form=form, usuario=usuario)

@admin_bp.route('/reportes/avanzados')
@login_required
@admin_required
def reportes_avanzados():
    """Reportes avanzados solo para admin"""
    return render_template('admin/reportes_avanzados.html')