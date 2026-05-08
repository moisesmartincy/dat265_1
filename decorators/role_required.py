from functools import wraps
from flask import flash, redirect, url_for, abort
from flask_login import current_user

def role_required(*roles):
    """Decorador para requerir roles específicos"""
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if not current_user.is_authenticated:
                flash('Por favor inicia sesión primero.', 'warning')
                return redirect(url_for('auth.login'))
            
            if current_user.rol.nombre not in roles:
                flash('No tienes permisos para acceder a esta sección.', 'danger')
                return redirect(url_for('auth.dashboard'))
            
            return f(*args, **kwargs)
        return decorated_function
    return decorator

def permission_required(permiso):
    """Decorador para requerir permiso específico"""
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if not current_user.is_authenticated:
                flash('Por favor inicia sesión primero.', 'warning')
                return redirect(url_for('auth.login'))
            
            if not current_user.tiene_permiso(permiso):
                flash('No tienes permisos para realizar esta acción.', 'danger')
                return redirect(url_for('auth.dashboard'))
            
            return f(*args, **kwargs)
        return decorated_function
    return decorator

def admin_required(f):
    """Decorador para requerir ser administrador"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated:
            return redirect(url_for('auth.login'))
        
        if not current_user.es_admin():
            abort(403)  # Forbidden
        
        return f(*args, **kwargs)
    return decorated_function