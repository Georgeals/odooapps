# Copyright ArtLine Ltd <http://artlinespb.ru>, 2019
# License OPL-1

{
    'name': 'Bank Statement Import 1C',
    'category': 'Accounting',
    'version': '11.0.1.0.1',
    'author': 'ArtLine',
    'website': 'https://artlinespb.ru',
    'depends': [
        'account_bank_statement_import',
    ],
    'data': [
        'wizards/account_bank_statement_import_1c_view.xml',
    ],
    "images": [
        'static/description/banner.png'
    ],
    "contributors": [
        "ArtLine <george@artlinespb.ru>",
    ],
    'installable': True,
    'license': 'OPL-1',
    'support': 'george@artlinespb.ru',
    'price': 39.99,
    'currency': 'EUR',
}
