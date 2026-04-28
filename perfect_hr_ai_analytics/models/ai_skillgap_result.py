from odoo import models, fields

class AISkillGapResult(models.Model):
    _name = 'ai.skillgap.result'
    _description = 'AI Skill Gap Analysis'
    
    employee_id = fields.Many2one('hr.employee', string='Employee', required=True, ondelete='cascade')
    analysis_date = fields.Date(string='Analysis Date', default=fields.Date.context_today)
    
    target_role_id = fields.Many2one('hr.job', string='Target Role')
    
    missing_skills = fields.Text(string='Missing Skills', help="List of skills")
    recommended_courses = fields.Text(string='Recommended Courses')
    
    readiness_score = fields.Float(string='Readiness Score', group_operator='avg')
    
    company_id = fields.Many2one('res.company', string='Company', related='employee_id.company_id', store=True)
