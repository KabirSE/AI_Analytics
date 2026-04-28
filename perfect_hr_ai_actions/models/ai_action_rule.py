from odoo import models, fields, api
from odoo.tools.safe_eval import safe_eval

class AIActionRule(models.Model):
    _name = 'ai.action.rule'
    _description = 'AI Automated Action Rule'

    name = fields.Char(string='Rule Name', required=True)
    model_id = fields.Many2one('ir.model', string='Target Model', required=True, ondelete='cascade',
                              domain="[('model', 'like', 'ai.%')]")
    model_name = fields.Char(related='model_id.model', string='Model Name', readonly=True, store=True)
    
    filter_domain = fields.Char(string='Domain Filter', required=True, default="[]", help="e.g. [('risk_score', '>', 0.75)]")
    active = fields.Boolean(default=True)
    
    action_type = fields.Selection([
        ('activity', 'Create Activity'),
        ('email', 'Send Email'),
        ('server_action', 'Run Server Action') # For extensibility
    ], string='Action Type', required=True, default='activity')
    
    # Activity Fields
    activity_type_id = fields.Many2one('mail.activity.type', string='Activity Type')
    activity_summary = fields.Char(string='Summary')
    activity_user_id = fields.Many2one('res.users', string='Assigned To')
    
    # Email Fields
    email_template_id = fields.Many2one('mail.template', string='Email Template')
    
    company_id = fields.Many2one('res.company', string='Company', required=True, default=lambda self: self.env.company)

    @api.model
    def _check_rules(self, records):
        """ Check all active rules for the model of the records """
        if not records:
            return
        model_name = records._name
        # Find model_id for this model name
        ir_model = self.env['ir.model'].sudo().search([('model', '=', model_name)], limit=1)
        if not ir_model:
            return
            
        rules = self.search([('model_id', '=', ir_model.id), ('active', '=', True)])
        for rule in rules:
            rule.process_rule(records)

    def process_rule(self, records):
        """ Process this rule for the given records """
        self.ensure_one()
        # Filter records based on domain
        try:
            domain = safe_eval(self.filter_domain)
            target_records = records.filtered_domain(domain)
        except Exception as e:
            # Log error
            return

        if not target_records:
            return

        if self.action_type == 'activity':
            self._create_activities(target_records)
        elif self.action_type == 'email':
            self._send_emails(target_records)

    def _create_activities(self, records):
        """ Create activities for records """
        vals_list = []
        for record in records:
            # Check for existing activity to avoid duplicates if needed? 
            # For now, just create.
            
            # Determine assignee: fallback to current user or specific user
            user_id = self.activity_user_id.id or self.env.user.id
            
            # If the record has an employee_id, maybe assign to their manager?
            # Keeping it simple as per requirements.
            
            vals_list.append({
                'res_id': record.id,
                'res_model_id': self.model_id.id,
                'activity_type_id': self.activity_type_id.id or self.env.ref('mail.mail_activity_data_todo').id,
                'summary': self.activity_summary or f"AI Alert: {self.name}",
                'user_id': user_id,
            })
        
        if vals_list:
            self.env['mail.activity'].create(vals_list)

    def _send_emails(self, records):
        """ Send emails """
        if not self.email_template_id:
            return
        for record in records:
            self.email_template_id.send_mail(record.id, force_send=False)
