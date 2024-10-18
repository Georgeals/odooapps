# Copyright ArtLine Ltd <http://artline-erp.ru>, 2019
# License OPL-1  
{
    'name': 'Bank Statement Import 1C',
    'category': 'Accounting',
    'version': '10.0.1.3',
    'author': 'ArtLine',
    'website': 'https://artline-erp.ru',
    'depends': [
        'account_bank_statement_import',
    ],
    'description': """
Импорт выписки из 1C
""",
    'data': [
        'wizards/account_bank_statement_import_1c_view.xml',
    ],
    "images": [
        'static/description/banner.png'
    ],
    "contributors": [
        "ArtLine <info@artline-erp.ru>",
    ],
    'installable': True,
    'license': 'OPL-1',
    'support': 'info@artline-erp.ru',
    'price': 39.99,
    'currency': 'EUR',
}