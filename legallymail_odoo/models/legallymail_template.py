from odoo import api, fields, models

class LegallyMailTemplate(models.Model):
    _name = 'legallymail.template'
    _description = 'LegallyMail Email Template'
    _order = 'name asc'

    name = fields.Char(string='Template Name', required=True)
    subject = fields.Char(string='Subject', required=True)
    body_html = fields.Html(string='Body', sanitize_attributes=False, required=True)
