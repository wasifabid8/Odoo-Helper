{
    'name': 'Remove Partner Receivable & Payable Account Restrictions',
    'version': '18.0.1.1.0',
    'summary': 'Allow any account to be selected in partner receivable and payable fields',
    'description': """
        Remove Partner Receivable & Payable Account Restrictions
        =======================================================
        
        By default, Odoo restricts the accounts that can be selected in the
        Partner Receivable and Partner Payable fields through predefined domains.
        
        This module removes those restrictions and allows users to select any
        account from the Chart of Accounts for partner receivable and payable
        properties.
        
        Features
        --------
        * Removes default account domain restrictions.
        * Allows selection of any account as Partner Receivable Account.
        * Allows selection of any account as Partner Payable Account.
        * Lightweight and easy to use.
        * No configuration required.
        * Compatible with Odoo 18.
        
        Usage
        -----
        Contacts → Customer/Vendor → Accounting
        
        Users can freely select any account in:
        * Account Receivable
        * Account Payable
        
        License
        -------
        LGPL-3
        
    """,
    'sequence': -100,
    'category': 'Accounting',
    'author': 'Global Solutions',
    'maintainer': 'Global Solutions',
    'website': 'https://www.globalsolutions.sa/',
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
