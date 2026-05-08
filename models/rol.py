from app import db
from datetime import datetime

class Rol(db.Model):
    __tablename__ = 'roles'
    
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(50), unique=True, nullable=False)
    descripcion = db.Column(db.String(255))
    nivel = db.Column(db.Integer, default=1)  # 1:Cliente, 2:Vendedor, 3:Inventario, 4:Admin, 5:SuperAdmin
    es_activo = db.Column(db.Boolean, default=True)
    fecha_creacion = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relaciones
    usuarios = db.relationship('Usuario', backref='rol', lazy=True)
    permisos = db.relationship('PermisoRol', backref='rol', lazy=True, cascade='all, delete-orphan')
    
    # Roles predefinidos
    ROLES = {
        'superadmin': 5,
        'admin_empresa': 4,
        'gerente': 3,
        'vendedor': 2,
        'inventario': 2,
        'cliente': 1,
        'invitado': 0
    }
    
    @staticmethod
    def crear_roles_predeterminados():
        roles_predeterminados = [
            ('superadmin', 'Administrador total del sistema', 5),
            ('admin_empresa', 'Administrador de empresa', 4),
            ('gerente', 'Gerente de tienda/negocio', 3),
            ('vendedor', 'Vendedor con permisos de venta', 2),
            ('inventario', 'Encargado de inventario', 2),
            ('cliente', 'Cliente de la empresa', 1),
            ('invitado', 'Usuario sin permisos', 0)
        ]
        
        for nombre, descripcion, nivel in roles_predeterminados:
            if not Rol.query.filter_by(nombre=nombre).first():
                rol = Rol(nombre=nombre, descripcion=descripcion, nivel=nivel)
                db.session.add(rol)
        db.session.commit()