from flask import Blueprint, render_template, jsonify, request
from flask_login import login_required, current_user
from decorators.role_required import role_required, permission_required
from models import db, Producto, Venta, Cliente
import json

vendedor_bp = Blueprint('vendedor', __name__, url_prefix='/vendedor')

@vendedor_bp.route('/punto-venta')
@login_required
@role_required('vendedor', 'gerente', 'admin_empresa')
def punto_venta():
    """Interfaz de punto de venta para vendedores"""
    productos = Producto.query.filter_by(
        empresa_id=current_user.empresa_id,
        estado='activo'
    ).all()
    
    clientes = Cliente.query.filter_by(empresa_id=current_user.empresa_id).all()
    
    return render_template('vendedor/punto_venta.html',
                         productos=productos,
                         clientes=clientes)

@vendedor_bp.route('/api/buscar-producto/<codigo>')
@login_required
@role_required('vendedor', 'gerente', 'admin_empresa')
def buscar_producto(codigo):
    """API para buscar producto por código (vendedores)"""
    producto = Producto.query.filter_by(
        empresa_id=current_user.empresa_id,
        codigo=codigo,
        estado='activo'
    ).first()
    
    if producto:
        return jsonify({
            'success': True,
            'producto': {
                'id': producto.id,
                'nombre': producto.nombre,
                'precio': producto.precio_venta,
                'stock': producto.stock_actual,
                'codigo': producto.codigo
            }
        })
    
    return jsonify({'success': False, 'message': 'Producto no encontrado'})

@vendedor_bp.route('/procesar-venta', methods=['POST'])
@login_required
@permission_required('ventas.crear')
def procesar_venta():
    """Procesar una venta (solo vendedores con permiso)"""
    data = request.get_json()
    
    # Validar stock
    for item in data['items']:
        producto = Producto.query.get(item['producto_id'])
        if producto.stock_actual < item['cantidad']:
            return jsonify({
                'success': False,
                'message': f'Stock insuficiente para {producto.nombre}'
            })
    
    # Crear venta
    venta = Venta(
        empresa_id=current_user.empresa_id,
        usuario_id=current_user.id,
        cliente_id=data.get('cliente_id'),
        total=data['total']
    )
    
    db.session.add(venta)
    db.session.commit()
    
    return jsonify({'success': True, 'venta_id': venta.id})

@vendedor_bp.route('/ventas-rapidas')
@login_required
@role_required('vendedor')
def ventas_rapidas():
    """Vista para ventas rápidas (sin cliente)"""
    return render_template('vendedor/ventas_rapidas.html')