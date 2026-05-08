from flask import Flask, render_template
from flask_login import current_user
from utils.menu_builder import MenuBuilder
from config import Config

# ... [código de inicialización anterior] ...

@app.context_processor
def inject_menu():
    """Inyectar menú dinámico en todas las plantillas"""
    if current_user.is_authenticated:
        menu_items = MenuBuilder.get_menu_for_user(current_user)
        
        # Colores e íconos por rol
        role_colors = {
            'superadmin': '#6f42c1, #4a2d8a',
            'admin_empresa': '#0d6efd, #0a58ca',
            'vendedor': '#198754, #146c43',
            'inventario': '#fd7e14, #e8590c',
            'cliente': '#6c757d, #495057'
        }
        
        role_icons = {
            'superadmin': 'fa-user-shield',
            'admin_empresa': 'fa-user-cog',
            'vendedor': 'fa-cash-register',
            'inventario': 'fa-clipboard-list',
            'cliente': 'fa-user'
        }
        
        return dict(
            menu_items=menu_items,
            role_colors=role_colors,
            role_icons=role_icons
        )
    return dict()

# ... [resto del código] ...

if __name__ == '__main__':
    # Ejecutar inicialización de roles si es primera vez
    with app.app_context():
        from models.rol import Rol
        from models.permiso import Permiso
        
        if Rol.query.count() == 0:
            print("🔧 Inicializando roles y permisos...")
            from scripts.init_roles import init_roles_and_permissions
            init_roles_and_permissions()
    
    app.run(debug=True, host='0.0.0.0', port=5000)