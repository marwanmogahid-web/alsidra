{
    'name': 'User Live Location',
    'version': '1.0',
    'summary': 'Track and display user live locations',
    'description': 'Module to track and display live locations of users.',
    'author': 'Your Company',
    'website': 'https://yourcompany.com',
    'category': 'Tools',
    'depends': ['base', 'base_geolocalize'],
    'data': [
        'security/ir.model.access.csv',
        'views/live_location_log.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'user_live_location/static/src/components/**/*'
        ]
    },
    'installable': True,
    'application': False,
}