from odoo import models, fields, api

class AIHRRequestLog(models.Model):
    _name = 'aihr.request.log'
    _description = 'AI HR API Request Log'
    _order = 'create_date desc'

    name = fields.Char(string='Request ID', readonly=True, copy=False)
    endpoint = fields.Char(string='API Endpoint', readonly=True)
    method = fields.Selection([('GET', 'GET'), ('POST', 'POST')], string='Method', readonly=True)
    status_code = fields.Char(string='Status Code', readonly=True)
    
    request_payload = fields.Text(string='Request Payload', readonly=True)
    response_payload = fields.Text(string='Response Payload', readonly=True)
    
    execution_time = fields.Float(string='Execution Time (s)', readonly=True)
    
    status = fields.Selection([
        ('success', 'Success'),
        ('failed', 'Failed'),
        ('error', 'Error')
    ], string='Status', readonly=True)

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if not vals.get('name') or vals.get('name') == '/':
                vals['name'] = self.env['ir.sequence'].next_by_code('aihr.request.log') or '/'
        return super().create(vals_list)
