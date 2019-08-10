# -*- coding: utf-8 -*-

import dateutil.parser
import StringIO

from openerp.tools.translate import _
from openerp import api, models
from openerp.exceptions import Warning as UserError


class AccountBankStatementImport(models.TransientModel):
		_inherit = "account.bank.statement.import"

		@api.model
		def _get_hide_journal_field(self):
				return self.env.context.get('journal_id') and True

		@api.model
		def _check_f(self, data_file):
				return data_file.strip().startswith('1CClientBankExchange')

		@api.model
		def _parse_file(self, data_file):
				data_file.decode('utf-8')
				raise UserError(_(data_file))
				if not self._check_f(data_file):
						return super(AccountBankStatementImport, self)._parse_file(
								data_file)

				try:
						file_data = ""
						for line in StringIO.StringIO(data_file).readlines():
								file_data += line
						if '\r\n' in file_data:
								data_list = file_data.split('\r\n')
						else:
								data_list = file_data.split('\n')
						header = data_list[0].strip()
				except:
						raise UserError(_('Could not decipher the 1C file.'))
				transactions = []
				vals_line = {}
				total = 0
				doc_name = ''
				if header == "1CClientBankExchange":
						vals_bank_statement = {}
						sum = 0
						zn = -1
						for line in data_list:
								line = line.strip()
								line = line.split("=")

								if not line:
										continue
								if line[0] == 'Дата':	# date of transaction
										vals_line['date'] = dateutil.parser.parse(
												line[1], fuzzy=True).date()
								elif line[0] == 'Сумма':	# Total amount
										sum = float(line[1].replace(',', ''))
								elif line[0] == 'СекцияДокумент':	# Check number
										doc_name = line[1]
										if 'name' in vals_line:
												vals_line['name'] = doc_name + "№ " + vals_line['name']
										else:
												vals_line['ref'] = line[1]
								elif line[0] == 'Номер':	# Check number
										if len(doc_name) > 0:
												vals_line['ref'] = doc_name + " № " + line[1]
										else:
												vals_line['ref'] = line[1]
								elif line[0] == 'НазначениеПлатежа':	# Payee
										vals_line['name'] = line[1]
								elif line[0] == 'ДатаПоступило':	# Payee
										zn = 1
								elif line[0] == 'ДатаСписано':	# Payee
										zn = -1
								elif line[0] == 'КонецДокумента':	# end of item
										transactions.append(vals_line)
										vals_line = {}
								else:
										pass
								if sum > 0 and 'name' in vals_line and len(vals_line['name']) > 0:
										sum = sum * zn
										vals_line['amount'] = sum
										total += sum
				else:
						raise UserError(_(
								"This file is either not a bank statement or is "
								"not correctly formed."
						))

				vals_bank_statement.update({
						'balance_end_real': total,
						'transactions': transactions
				})
				return None, None, [vals_bank_statement]
