{
    'name': 'Customer Service Management',
    'version': '19.0.1.0.0',
    'category': 'Services',
    'summary': 'Quản lý dịch vụ chăm sóc khách hàng',
    'description': """
        Module quản lý dịch vụ khách hàng bao gồm:
        - Quản lý dịch vụ
        - Quy trình nghiệp vụ
        - Task/công việc
        - Đề xuất xử lý và phê duyệt
        - Audit log
    """,
    'author': 'Nguyên Khang',
    'depends': ['base', 'mail'],
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'views/service_views.xml',
        'views/service_business_views.xml',
        'views/service_task_views.xml',
        'views/service_proposal_views.xml',
        'views/service_audit_log_views.xml',
        'views/service_configuration_views.xml',
        'views/menu.xml',
    ],
    'installable': True,
    'application': True,
    'auto_install': False,
    'license': 'LGPL-3',
}