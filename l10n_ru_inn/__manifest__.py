# -*- coding: utf-8 -*-
##############################################################################
#
#    ArtLineStudio Ltd.
#    Copyright (C) 2020-TODAY ArtLineStudio(<https://artline-erp.ru/>).
#    Author: George Yanguzov(<info@artline-erp.ru>)
#    License OPL-1
#
##############################################################################
{
    'name': "Autocomplete Russian company details",
    'summary': """
        Autofill company details by INN from dadata.ru""",
    # 'description': """ """,
    'author': "ArtLine",
    'company': 'ArtLineStudio LTD',
    'website': "https://artline-erp.ru/modul-zapolnenie-rekvizitov-inn",
    'category': 'Uncategorized',
    'version': '10.0.1.0',
    'depends': ['base', 'l10n_ru_doc'],
    'data': [
        'views/views.xml',
    ],
    'license': 'OPL-1',
    'support': 'info@artline-erp.ru',
    'price': 100.00,
    'currency': 'EUR',
}