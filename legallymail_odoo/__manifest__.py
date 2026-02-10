{
    'name': 'LegallyMail Certified Email',
    'version': '1.0',
    'summary': 'Send and track certified emails directly from Odoo.',
    'description': """
        Send certified emails using LegallyMail API.
        Features:
        - Certified Email sending wizard
        - Email tracking log
        - Configuration for API Token log
        - Automatic updates of status
    """,
    'category': 'Tools',
    'author': 'LegallyMail',
    'website': 'https://legallymail.com',
    'depends': ['base', 'mail'],
    'data': [
        'security/ir.model.access.csv',
        'views/res_config_settings_views.xml',
        'views/legallymail_log_views.xml',
        'views/res_partner_views.xml',
        'views/legallymail_template_views.xml',
        'wizard/legallymail_send_wizard_views.xml',
        'views/menus.xml',
    ],
    'images': ['static/description/icon.png', 'images/main_screenshot.png', 'images/cover.png','images/main_1.png'],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}
