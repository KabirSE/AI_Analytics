from odoo import models, fields

class AIPerformanceResult(models.Model):
    _name = 'ai.performance.result'
    _description = 'AI Performance Analysis'
    _order = 'analysis_date desc'

    employee_id = fields.Many2one('hr.employee', string='Employee', required=True, ondelete='cascade')
    analysis_date = fields.Date(string='Analysis Date', default=fields.Date.context_today, required=True)
    
    performance_index = fields.Float(string='Performance Index', group_operator='avg')
    burnout_risk = fields.Float(string='Burnout Risk', group_operator='avg')
    bias_score = fields.Float(string='Bias Score')
    
    key_strengths = fields.Text(string='Key Strengths')
    areas_for_improvement = fields.Text(string='Areas for Improvement')
    
    company_id = fields.Many2one('res.company', string='Company', related='employee_id.company_id', store=True)
