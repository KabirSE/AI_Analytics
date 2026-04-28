from odoo import models, fields, api

class AIAttritionResult(models.Model):
    _name = 'ai.attrition.result'
    _description = 'AI Attrition Analysis Result'
    _order = 'analysis_date desc, risk_score desc'

    employee_id = fields.Many2one('hr.employee', string='Employee', required=True, ondelete='cascade')
    analysis_date = fields.Date(string='Analysis Date', default=fields.Date.context_today, required=True)
    
    risk_score = fields.Float(string='Risk Score', group_operator='avg', help="0 to 1 scale")
    risk_level = fields.Selection([
        ('Low', 'Low'),
        ('Medium', 'Medium'),
        ('High', 'High'),
        ('Critical', 'Critical')
    ], string='Risk Level', compute='_compute_risk_level', store=True)
    
    key_factors = fields.Text(string='Key Risk Factors', help="JSON string or comma-separated list of factors")
    recommended_actions = fields.Text(string='Recommended Actions')
    
    company_id = fields.Many2one('res.company', string='Company', related='employee_id.company_id', store=True)

    @api.depends('risk_score')
    def _compute_risk_level(self):
        for record in self:
            if record.risk_score >= 0.8:
                record.risk_level = 'Critical'
            elif record.risk_score >= 0.6:
                record.risk_level = 'High'
            elif record.risk_score >= 0.3:
                record.risk_level = 'Medium'
            else:
                record.risk_level = 'Low'

    _sql_constraints = [
        ('employee_date_uniq', 'unique(employee_id, analysis_date)', 'An analysis for this employee already exists for this date.')
    ]
