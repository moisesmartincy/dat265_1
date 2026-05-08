#!/usr/bin/env python3
"""
Script para inicializar roles y permisos en la base de datos
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import create_app, db
from models.rol import Rol
from models.permiso import Permiso, PermisoRol
from models.usuario import Usuario
from models.empresa import Empresa

app = create_app()

def init_roles_and_permissions():
    """Inicializar roles y permisos predeterminados"""
    with app.app_context():
        # Crear roles predeterminados
        Rol.crear_roles_predeterminados()
        print("✅ Roles creados")
        
        # Crear permisos predeterminados
        Permiso.crear_permisos_predeterminados()
        print("✅ Permisos creados")
        
        # Asignar permisos a roles
        asignar_permisos_a_roles()
        print("✅ Permisos asignados a roles")
        
        print("🎉 Sistema de roles y permisos inicializado correctamente")

def asignar_permisos_a_roles():
    """Asignar permisos a cada rol"""
    
    # Mapeo de permisos por rol
    permisos_por_rol = {
        'superadmin': ['todos'],  # Todos los permisos
        'admin_empresa': [
            'usuarios.ver', 'usuarios.crear', 'usuarios.editar',
            'productos.ver', 'productos.crear', 'productos.editar', 'productos.eliminar', 'productos.precios',
            'inventario.ver', 'inventario.ajustar', 'inventario.transferir',
            'ventas.ver', 'ventas.crear', 'ventas.anular', 'ventas.reportes',
            'clientes.ver', 'clientes.crear', 'clientes.editar',
            'reportes.ver', 'reportes.exportar',
            'configuracion.ver', 'configuracion.modificar'
        ],
        'gerente': [
            'productos.ver', 'productos.crear', 'productos.editar',
            'inventario.ver', 'inventario.ajustar',
            'ventas.ver', 'ventas.crear', 'ventas.anular', 'ventas.reportes',
            'clientes.ver', 'clientes.crear', 'clientes.editar',
            'reportes.ver'
        ],
        'vendedor': [
            'ventas.ver', 'ventas.crear',
            'clientes.ver', 'clientes.crear',
            'productos.ver',
            'reportes.ver'
        ],
        'inventario': [
            'productos.ver', 'productos.crear', 'productos.editar',
            'inventario.ver', 'inventario.ajustar', 'inventario.transferir',
            'reportes.ver'
        ],
        'cliente': [
            'productos.ver'
        ]
    }
    
    for rol_nombre, permisos in permisos_por_rol.items():
        rol = Rol.query.filter_by(nombre=rol_nombre).first()
        
        if not rol:
            continue
        
        # Si es superadmin, asignar todos los permisos
        if rol_nombre == 'superadmin':
            todos_permisos = Permiso.query.all()
            for permiso in todos_permisos:
                if not PermisoRol.query.filter_by(rol_id=rol.id, permiso_id=permiso.id).first():
                    permiso_rol = PermisoRol(rol_id=rol.id, permiso_id=permiso.id, concedido=True)
                    db.session.add(permiso_rol)
        else:
            # Asignar permisos específicos
            for codigo_permiso in permisos:
                permiso = Permiso.query.filter_by(codigo=codigo_permiso).first()
                if permiso:
                    if not PermisoRol.query.filter_by(rol_id=rol.id, permiso_id=permiso.id).first():
                        permiso_rol = PermisoRol(rol_id=rol.id, permiso_id=permiso.id, concedido=True)
                        db.session.add(permiso_rol)
    
    db.session.commit()

def crear_usuario_superadmin():
    """Crear usuario superadmin inicial"""
    with app.app_context():
        # Crear empresa del sistema
        empresa_sistema = Empresa.query.filter_by(tenant_id='system').first()
        if not empresa_sistema:
            empresa_sistema = Empresa(
                tenant_id='system',
                nombre='Sistema Administrador',
                email='admin@system.com',
                plan='premium',
                estado='activa'
            )
            db.session.add(empresa_sistema)
            db.session.flush()
        
        # Crear rol superadmin si no existe
        rol_superadmin = Rol.query.filter_by(nombre='superadmin').first()
        
        # Crear usuario superadmin
        superadmin = Usuario.query.filter_by(email='superadmin@system.com').first()
        if not superadmin:
            superadmin = Usuario(
                empresa_id=empresa_sistema.id,
                rol_id=rol_superadmin.id,
                nombre='Super Administrador',
                email='superadmin@system.com',
                estado='activo'
            )
            superadmin.password = 'Admin123!'  # Cambiar en producción
            
            db.session.add(superadmin)
            db.session.commit()
            
            print("✅ Usuario superadmin creado")
            print("   Email: superadmin@system.com")
            print("   Password: Admin123!")
            print("   ⚠️ Cambia esta contraseña inmediatamente!")

if __name__ == '__main__':
    init_roles_and_permissions()
    crear_usuario_superadmin()