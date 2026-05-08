from flask import current_app
from models.usuario import Usuario

class MenuBuilder:
    """Clase para construir menús dinámicos según roles"""
    
    @staticmethod
    def get_menu_for_user(usuario):
        """Obtener menú según rol del usuario"""
        menus = {
            'superadmin': MenuBuilder._get_superadmin_menu(),
            'admin_empresa': MenuBuilder._get_admin_menu(),
            'gerente': MenuBuilder._get_gerente_menu(),
            'vendedor': MenuBuilder._get_vendedor_menu(),
            'inventario': MenuBuilder._get_inventario_menu(),
            'cliente': MenuBuilder._get_cliente_menu(),
        }
        
        return menus.get(usuario.rol.nombre, MenuBuilder._get_cliente_menu())
    
    @staticmethod
    def _get_superadmin_menu():
        """Menú para Super Admin"""
        return {
            'dashboard': {'icon': 'fas fa-tachometer-alt', 'label': 'Dashboard', 'url': 'admin.dashboard'},
            'empresas': {'icon': 'fas fa-building', 'label': 'Empresas', 'url': 'admin.empresas'},
            'usuarios': {'icon': 'fas fa-users', 'label': 'Usuarios', 'url': 'admin.usuarios'},
            'planes': {'icon': 'fas fa-credit-card', 'label': 'Planes', 'url': 'admin.planes'},
            'reportes': {'icon': 'fas fa-chart-bar', 'label': 'Reportes', 'url': 'admin.reportes'},
            'configuracion': {'icon': 'fas fa-cog', 'label': 'Configuración', 'url': 'admin.configuracion'}
        }
    
    @staticmethod
    def _get_admin_menu():
        """Menú para Admin de Empresa"""
        return {
            'dashboard': {'icon': 'fas fa-tachometer-alt', 'label': 'Dashboard', 'url': 'auth.dashboard'},
            'usuarios': {'icon': 'fas fa-users', 'label': 'Usuarios', 'url': 'admin.usuarios_empresa'},
            'productos': {'icon': 'fas fa-box', 'label': 'Productos', 'url': 'productos.lista'},
            'inventario': {'icon': 'fas fa-clipboard-list', 'label': 'Inventario', 'url': 'inventario.stock'},
            'ventas': {'icon': 'fas fa-shopping-cart', 'label': 'Ventas', 'url': 'ventas.historial'},
            'clientes': {'icon': 'fas fa-users', 'label': 'Clientes', 'url': 'ventas.clientes'},
            'reportes': {'icon': 'fas fa-chart-bar', 'label': 'Reportes', 'url': 'reportes.ventas'},
            'configuracion': {'icon': 'fas fa-cog', 'label': 'Configuración', 'url': 'empresa.configuracion'}
        }
    
    @staticmethod
    def _get_gerente_menu():
        """Menú para Gerente"""
        return {
            'dashboard': {'icon': 'fas fa-tachometer-alt', 'label': 'Dashboard', 'url': 'auth.dashboard'},
            'productos': {'icon': 'fas fa-box', 'label': 'Productos', 'url': 'productos.lista'},
            'inventario': {'icon': 'fas fa-clipboard-list', 'label': 'Inventario', 'url': 'inventario.stock'},
            'ventas': {'icon': 'fas fa-shopping-cart', 'label': 'Ventas', 'url': 'ventas.historial'},
            'clientes': {'icon': 'fas fa-users', 'label': 'Clientes', 'url': 'ventas.clientes'},
            'reportes': {'icon': 'fas fa-chart-bar', 'label': 'Reportes', 'url': 'reportes.ventas'}
        }
    
    @staticmethod
    def _get_vendedor_menu():
        """Menú para Vendedor"""
        return {
            'dashboard': {'icon': 'fas fa-tachometer-alt', 'label': 'Dashboard', 'url': 'auth.dashboard'},
            'ventas': [
                {'icon': 'fas fa-cash-register', 'label': 'Nueva Venta', 'url': 'ventas.nueva'},
                {'icon': 'fas fa-history', 'label': 'Historial', 'url': 'ventas.historial'}
            ],
            'clientes': {'icon': 'fas fa-users', 'label': 'Clientes', 'url': 'ventas.clientes'},
            'productos': {'icon': 'fas fa-box', 'label': 'Productos', 'url': 'productos.lista_publica'}
        }
    
    @staticmethod
    def _get_inventario_menu():
        """Menú para Encargado de Inventario"""
        return {
            'dashboard': {'icon': 'fas fa-tachometer-alt', 'label': 'Dashboard', 'url': 'auth.dashboard'},
            'productos': {'icon': 'fas fa-box', 'label': 'Productos', 'url': 'productos.lista'},
            'inventario': [
                {'icon': 'fas fa-clipboard-list', 'label': 'Stock Actual', 'url': 'inventario.stock'},
                {'icon': 'fas fa-exchange-alt', 'label': 'Movimientos', 'url': 'inventario.movimientos'},
                {'icon': 'fas fa-exclamation-triangle', 'label': 'Alertas', 'url': 'inventario.alertas'}
            ],
            'reportes': {'icon': 'fas fa-chart-bar', 'label': 'Reportes', 'url': 'reportes.inventario'}
        }
    
    @staticmethod
    def _get_cliente_menu():
        """Menú para Cliente"""
        return {
            'catalogo': {'icon': 'fas fa-store', 'label': 'Catálogo', 'url': 'cliente.catalogo'},
            'mis_pedidos': {'icon': 'fas fa-shopping-bag', 'label': 'Mis Pedidos', 'url': 'cliente.pedidos'},
            'perfil': {'icon': 'fas fa-user', 'label': 'Mi Perfil', 'url': 'cliente.perfil'}
        }