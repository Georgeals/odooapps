# -*- coding: utf-8 -*-
##############################################################################
#
#    ArtLineStudio Ltd.
#    Copyright (C) 2021-TODAY ArtLineStudio(<https://artline-erp.ru/>).
#    Author: George Yanguzov(<info@artline-erp.ru>)
#    you can modify it under the terms of the GNU LESSER
#    GENERAL PUBLIC LICENSE (LGPL v3), Version 3.
#    This program is distributed in the hope that it will be useful,
#    but WITHOUT ANY WARRANTY; without even the implied warranty of
#    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#    GNU LESSER GENERAL PUBLIC LICENSE (LGPL v3) for more details.
#
#    You should have received a copy of the GNU LESSER GENERAL PUBLIC LICENSE
#    GENERAL PUBLIC LICENSE (LGPL v3) along with this program.
#    If not, see <http://www.gnu.org/licenses/>.
#
##############################################################################

import base64
from lxml import etree
from io import BytesIO
import uuid

from datetime import datetime

from odoo import models, fields, api, _
from odoo.exceptions import UserError
from odoo.release import version_info
from odoo.tools import DEFAULT_SERVER_DATE_FORMAT

from odoo.addons.l10n_ru_doc.report_helper import QWebHelper

SVOEDOTPR_ATTR = {u'ИННЮЛ': u"7605016030",
                  u'ИдЭДО': u"2BE",
                  u'НаимОрг': u"ООО \"Компания \"Тензор\""}


class AccountInvoice(models.Model):
    _inherit = "account.invoice"

    edi_document_ids = fields.One2many(
        comodel_name='account.edi.document',
        inverse_name='invoice_id',
        string='Electronic Document for an Invoice'
    )
    edi_state = fields.Selection(
        selection=[('to_send', 'To Send'), ('sent', 'Sent'), ('to_cancel', 'To Cancel'), ('cancelled', 'Cancelled')],
        string="Electronic invoicing",
        store=True,
        compute='_compute_edi_state',
        help='The aggregated state of all the EDIs of this invoice')
    sbis_guid = fields.Char(string='GUID', readonly=True, copy=False)
    sbis_url = fields.Char(string='SBIS url', readonly=True, copy=False)
    sbis_state = fields.Char(string='SBIS state', readonly=True, copy=False)
    # sbis_upload = fields.Boolean()
    # todo: cron sbis_state https://sbis.ru/help/integration/api/all_methods/read_doc/?

    @api.depends('edi_document_ids.state')
    def _compute_edi_state(self):
        for move in self:
            all_states = set(
                move.edi_document_ids.mapped('state'))
            if all_states == {'sent'}:
                move.edi_state = 'sent'
            elif all_states == {'cancelled'}:
                move.edi_state = 'cancelled'
            elif 'to_send' in all_states:
                move.edi_state = 'to_send'
            elif 'to_cancel' in all_states:
                move.edi_state = 'to_cancel'
            else:
                move.edi_state = False

    def upload_document_to_sbis(self):
        """Upload the document to the SBIS"""
        context = dict(self._context or {})
        context['active_ids'] = self.ids
        return {
            'name': _('Sbis Exchange'),
            'type': 'ir.actions.act_window',
            'res_model': 'account.invoice.sbis',
            'views': [[False, 'form']],
            'context': context,
            'target': 'new',
        }

    def update_state_sbis(self):
        """Update the state of the SBIS document"""
        context = dict(self._context or {})
        context['active_ids'] = self.ids
        sbis = self.env['account.invoice.sbis'].with_context(context).create({'mode_type': 'update'})
        # sbis = self.env['account.invoice.sbis'].with_context({'active_ids': self.ids}).create({'mode_type': 'update'})
        sbis.upload_document_to_sbis()

    def create_edi_documents_pdf(self, edi_document_type):
        self.ensure_one()
        if edi_document_type == 'updschf':
            self.create_edi_document_pdf('l10n_ru_utd.invoice_report_utd')
        elif edi_document_type == 'aktnaklschf':
            types = self.mapped('invoice_line_ids.product_id.type')
            if u'service' in types:
                self.create_edi_document_pdf('l10n_ru_doc.report_act')
            if u'consu' in types:
                self.create_edi_document_pdf('l10n_ru_doc.report_bill')
            self.create_edi_document_pdf('l10n_ru_doc.report_invoice')

    def create_edi_document_pdf(self, report_xml_id):
        helper = QWebHelper()
        report_pdf = self.env['report'].get_pdf([self.id], report_xml_id)
        edi_utd_id = self.env['account.edi.document'].create({
            'invoice_id': self.id,
            'state': 'to_send'
        })
        # report_xml_id = self.env['ir.actions.report.xml'].search([('report_name', '=', report_xml_id)])
        if report_xml_id == 'l10n_ru_utd.invoice_report_utd':
            doc_type = u'УПД'
        elif report_xml_id == 'l10n_ru_doc.report_act':
            doc_type = u'Акт'
        elif report_xml_id == 'l10n_ru_doc.report_bill':
            doc_type = u'Товарная накладная'
        elif report_xml_id == 'l10n_ru_doc.report_invoice':
            doc_type = u'Счет-фактура'
        else:
            raise Exception('Unknown EDI document type. Name: %s not in act, bill, invoice...' % report_xml_id)
        invoice_date = datetime.strptime(self.date, DEFAULT_SERVER_DATE_FORMAT)
        name = u'%s %s № %s на сумму %s р.' % (doc_type, invoice_date.strftime("%d.%m.%y"),
                                               helper.numer(self.number), self.amount_total)
        if self.amount_tax:
            name += u', в т.ч. НДС %s р.' % self.amount_tax
        fname = name.replace(u' ', u'_').replace(u'.', u'_').replace(u',', u'_') + u'.pdf'
        # fname = report_xml_id.name.replace(' ', '_').lower() + '_' + helper.numer(self.number) + '.pdf'
        edi_utd_id.attachment_id = self.env['ir.attachment'].create({
            'name': name,
            'res_id': edi_utd_id.id,
            'res_model': unicode(edi_utd_id._name),
            'datas': report_pdf.encode('base64'),
            'datas_fname': fname,
            'type': 'binary',
        }).id
        self.edi_document_ids = [(4, edi_utd_id.id, _)]

    def open_sbis_url(self):
        return {'type': 'ir.actions.act_url',
                'name': "SBIS url",
                'target': 'new',
                'url': self.sbis_url,
                }
