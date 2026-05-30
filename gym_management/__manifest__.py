{
    'name': 'Gym Management System',
    'summary': 'إدارة الأعضاء، الاشتراكات، والمدربين للجيم',
    'version': '1.0',
    'category': 'Sports',
    'author': 'Ahmed',
    'depends': ['base', 'mail', 'account'], # نعتمد على الحسابات والـ mail للدردشة والتنبيهات
    'data': [
        'security/ir.model.access.csv',
        'views/views.xml',
    ],
    'installable': True,
    'application': True,
}
