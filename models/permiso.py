from app import db
from datetime import datetime

class Permiso(db.Model):
    __tablename__ = 'permisos'
    
    id = db.Column(db.Integer, primary_key=True)
    modulo = db.Column(db.String(50), nullable=False)
    accion = db.Column(db.String(50), nullable=False)
    descripcion = db.Column(db.String(255))
    codigo = db.Column(db.String(100), unique=True, nullable=False)  # Ej: 'productos.crear'
    
    roles = db.relationship('PermisoRol', backref='permiso', lazy=True, cascade='all, delete-orphan')
    
    @staticmethod
    def crear_permisos_predeterminados():
        permisos = [
            # Módulo de Usuarios
            ('usuarios', 'ver', 'Ver usuarios', 'usuarios.ver'),
            ('usuarios', 'crear', 'Crear usuarios', 'usuarios.crear'),
            ('usuarios', 'editar', 'Editar usuarios', 'usuarios.editar'),
            ('usuarios', 'eliminar', 'Eliminar usuarios', 'usuarios.eliminar'),
            
            # Módulo de Productos
            ('productos', 'ver', 'Ver productos', 'productos.ver'),
            ('productos', 'crear', 'Crear productos', 'productos.crear'),
            ('productos', 'editar', 'Editar productos', 'productos.editar'),
            ('productos', 'eliminar', 'Eliminar productos', 'productos.eliminar'),
            ('productos', 'precios', 'Modificar precios', 'productos.precios'),
            
            # Módulo de Inventario
            ('inventario', 'ver', 'Ver inventario', 'inventario.ver'),
            ('inventario', 'ajustar', 'Ajustar inventario', 'inventario.ajustar'),
            ('inventario', 'transferir', 'Transferir stock', 'inventario.transferir'),
            
            # Módulo de Ventas
            ('ventas', 'ver', 'Ver ventas', 'ventas.ver'),
            ('ventas', 'crear', 'Crear ventas', 'ventas.crear'),
            ('ventas', 'anular', 'Anular ventas', 'ventas.anular'),
            ('ventas', 'reportes', 'Ver reportes de ventas', 'ventas.reportes'),
            
            # Módulo de Clientes
            ('clientes', 'ver', 'Ver clientes', 'clientes.ver'),
            ('clientes', 'crear', 'Crear clientes', 'clientes.crear'),
            ('clientes', 'editar', 'Editar clientes', 'clientes.editar'),
            
            # Módulo de Reportes
            ('reportes', 'ver', 'Ver reportes', 'reportes.ver'),
            ('reportes', 'exportar', 'Exportar reportes', 'reportes.exportar'),
            
            # Módulo de Configuración
            ('configuracion', 'ver', 'Ver configuración', 'configuracion.ver'),
            ('configuracion', 'modificar', 'Modificar configuración', 'configuracion.modificar'),
        ]
        
        for modulo, accion, descripcion, codigo in permisos:
            if not Permiso.query.filter_by(codigo=codigo).first():
                permiso = Permiso(modulo=modulo, accion=accion, 
                                descripcion=descripcion, codigo=codigo)
                db.session.add(permiso)
        db.session.commit()

class PermisoRol(db.Model):
    __tablename__ = 'permisos_roles'
    
    id = db.Column(db.Integer, primary_key=True)
    rol_id = db.Column(db.Integer, db.ForeignKey('roles.id'), nullable=False)
    permiso_id = db.Column(db.Integer, db.ForeignKey('permisos.id'), nullable=False)
    concedido = db.Column(db.Boolean, default=True)
    
    __table_args__ = (db.UniqueConstraint('rol_id', 'permiso_id', name='uq_rol_permiso'),)