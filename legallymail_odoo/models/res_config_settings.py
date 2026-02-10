from odoo import api, fields, models

class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    legallymail_api_token = fields.Char(string='LegallyMail API Token', config_parameter='legallymail.api_token')
    legallymail_api_url = fields.Char(string='LegallyMail API URL', config_parameter='legallymail.api_url', default='https://legallymail.com')
