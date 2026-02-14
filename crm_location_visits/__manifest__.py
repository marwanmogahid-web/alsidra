{
    'name': 'CRM Location Visits',
    'version': '1.0.0',
    'summary': 'Track and manage CRM location visits',
    'description': 'Module to track visits to customer locations in CRM.',
    'author': 'Your Name',
    'website': 'https://yourwebsite.com',
    'category': 'CRM',
    'depends': ['user_live_location', 'crm', 'product'],
    'data': [
        'data/ir_sequence.xml',
        'security/ir.model.access.csv',
        'views/location_visit.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
}