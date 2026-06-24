{
    'name': 'Partner Account Domain Override',
    'version': '18.0.1.0.0',
    'summary': 'Show all accounts in receivable and payable account fields',
    'description': """
        Partner Account Domain Override
        ===============================
        
        This module removes the default domain restriction on partner
        receivable and payable account fields and allows users to select
        any account from the chart of accounts.
        
        Features
        --------
        * Removes account domain restrictions.
        * Allows selection of any account in receivable account field.
        * Allows selection of any account in payable account field.
        * Compatible with Odoo 18 Accounting.
        
        """,
    'sequence': -100,
    'category': 'Accounting',
    'author': 'Wasif Abid',
    'maintainer': 'Wasif Abid',
    'website': 'Coming Soon',
    'license': 'LGPL-3',
    'depends': [
        'account',
    ],
    'data': [
        'views/res_partner_views.xml',
    ],
    'demo': [],
    'qweb': [],
    'images': [
        'static/description/banner.png',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
}
