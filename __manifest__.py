{
    'name': 'Customer Care Dashboard',
    'version': '15.0.1.0.0',
    'category': 'Project',
    'summary': 'Dashboard tổng quan chăm sóc khách hàng',
    'description': """
        Module này triển khai Dashboard Chăm sóc Khách hàng tích hợp với ứng dụng Project.
    """,
    'author': 'Digital Odoo',
    'website': 'https://www.digitalodoo.com',
    'depends': ['project', 'hr'],
    'data': [
        'security/ir.model.access.csv',
        'views/project_task_inherit_views.xml',
        'views/project_dashboard_views.xml',
        'views/menus.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'digi_customer_care_dashboard/static/src/css/dashboard.css',
            'digi_customer_care_dashboard/static/src/js/dashboard.js',
        ],
    },
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
} 