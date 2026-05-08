from app import db
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime, timedelta
import jwt

class Usuario(UserMixin, db.Model):
    __tablename__ = 'usuarios'
    
    id = db.Column(db.Integer, primary_key=True)
    empresa_id = db.Column(db.Integer, db.ForeignKey('empresas.id'), nullable=False)
    rol_id = db.Column(db.Integer, db.ForeignKey('roles.id'), nullable=False)
    nombre = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    telefono = db.Column(db.String(20))
    avatar = db.Column(db.String(255))
    estado = db.Column(db.String(20), default='activo')  # activo, inactivo, suspendido
    ultimo_login = db.Column(db.DateTime)
    token_recuperacion = db.Column(db.String(100))
    token_expiracion = db.Column(db.DateTime)
    fecha_creacion = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Métodos de contraseña
    @property
    def password(self):
        raise AttributeError('password is not a readable attribute')
    
    @password.setter
    def password(self, password):
        self.password_hash = generate_password_hash(password)
    
    def verify_password(self, password):
        return check_password_hash(self.password_hash, password)
    
    # Métodos de permisos
    def tiene_permiso(self, codigo_permiso):
        """Verificar si usuario tiene un permiso específico"""
        from models.permiso import PermisoRol
        
        permiso_rol = PermisoRol.query.join(PermisoRol.permiso)\
            .filter(
                PermisoRol.rol_id == self.rol_id,
                Permiso.codigo == codigo_permiso,
                PermisoRol.concedido == True
            ).first()
        
        return permiso_rol is not None
    
    def puede_ver_modulo(self, modulo):
        """Verificar si usuario puede ver un módulo"""
        permisos_modulo = [
            f'{modulo}.ver',
            f'{modulo}.crear',
            f'{modulo}.editar',
            f'{modulo}.eliminar'
        ]
        
        for permiso in permisos_modulo:
            if self.tiene_permiso(permiso):
                return True
        return False
    
    def es_admin(self):
        return self.rol.nombre in ['superadmin', 'admin_empresa']
    
    def es_vendedor(self):
        return self.rol.nombre in ['vendedor', 'gerente', 'admin_empresa', 'superadmin']
    
    def es_inventario(self):
        return self.rol.nombre in ['inventario', 'gerente', 'admin_empresa', 'superadmin']
    
    # Token JWT
    def generar_token(self, expires_sec=3600):
        payload = {
            'user_id': self.id,
            'exp': datetime.utcnow() + timedelta(seconds=expires_sec),
            'rol': self.rol.nombre,
            'empresa_id': self.empresa_id
        }
        return jwt.encode(payload, current_app.config['SECRET_KEY'], algorithm='HS256')