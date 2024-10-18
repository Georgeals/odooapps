# -*- coding: utf-8 -*-
{
    'name': "Sbis exchange",
    'summary': """
        Sbis exchange""",
    # 'description': < auto-loaded from README file
    'author': "ArtLine",
    'company': 'ArtLineStudio LTD',
    'website': "https://artline-erp.ru/modul-odoo-integraciya-sbis/",
    'category': 'Uncategorized',
    'version': '10.0.1.1',
    'depends': ['base', 'account', 'l10n_ru_doc', 'l10n_ru_utd'],
    'data': [
        'security/ir.model.access.csv',
        'views/account_config_setting_views.xml',
        'views/account_invoice_views.xml',
        'wizard/sbis_exchange_view.xml'
    ],
    'license': 'OPL-1',
    'support': 'info@artline-erp.ru',
    'price': 100.00,
    'currency': 'EUR',
}