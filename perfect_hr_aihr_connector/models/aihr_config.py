from odoo import models, fields, api
from odoo.exceptions import ValidationError

class AIHRConfig(models.Model):
    _name = 'aihr.config'
    _description = 'AI HR Configuration'
    _inherit = ['mail.thread']

    name = fields.Char(string='Config Name', default='AI HR Connection', required=True)
    active = fields.Boolean(default=True)
    
    api_base_url = fields.Char(string='API Base URL', required=True, 
                              help="Endpoint URL of the external AI HR platform",
                              tracking=True)
    
    api_key = fields.Char(string='API Key', required=True, groups="perfect_hr_ai_security.group_ai_hr_admin",
                         help="Secret API Key", tracking=True)
    
    tenant_id = fields.Char(
        string='Tenant ID',
        required=False,
        help="Optional tenant identifier. Leave empty if your provider does not require it."
    )
    
    sync_frequency = fields.Selection([
        ('daily', 'Daily'),
        ('weekly', 'Weekly'),
        ('monthly', 'Monthly')
    ], string='Sync Frequency', default='daily', tracking=True)
    
    timeout_seconds = fields.Integer(string='Timeout (seconds)', default=30)
    company_id = fields.Many2one('res.company', string='Company', required=True, default=lambda self: self.env.company)
    
    @api.constrains('api_base_url')
    def _check_url(self):
        for record in self:
            if record.api_base_url and not record.api_base_url.startswith(('http://', 'https://')):
                raise ValidationError("API Base URL must start with http:// or https://")

    def action_test_connection(self):
        """ Test the API connection """
        self.ensure_one()
        # To be implemented with connector logic
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'title': 'Connection Test',
                'message': 'Connection Successful (Mocked)',
                'sticky': False,
                'type': 'success',
            }
        }
