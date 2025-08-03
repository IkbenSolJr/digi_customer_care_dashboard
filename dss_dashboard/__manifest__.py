{
    'name': "DSS Dashboard Analytics",
    'summary': "Dashboard tổng quan cho module DSS Customers với các thống kê và phân tích chi tiết",
    'description': """
        Module Dashboard Analytics cho DSS Customers
        
        Tính năng chính:
        - Thống kê tổng quan khách hàng theo visa, trạng thái
        - Biểu đồ phân tích đào tạo nghề và tiếng Anh
        - Theo dõi tiến độ hồ sơ và phỏng vấn
        - Báo cáo hiệu suất cố vấn viên
        - Dashboard tương tác với filters và drill-down
    """,
    'author': "DSS Education",
    'website': "https://dsseducation.com",
    'category': 'Reporting',
    'version': '15.0.1.0.0',
    'depends': [
        'base', 
        'web', 
        'dsscustomers'  # Phụ thuộc vào module gốc
    ],
    'data': [
        'security/dashboard_security.xml',
        'security/ir.model.access.csv',
        'data/dashboard_data.xml',
        'views/dashboard_view.xml',
        'views/customer_analysis_view.xml',
        'views/menu.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'dss_dashboard/static/src/css/dashboard.css',
            'dss_dashboard/static/src/js/dashboard.js',
        ],
    },
    'installable': True,
    'application': False,
    'auto_install': False,
}