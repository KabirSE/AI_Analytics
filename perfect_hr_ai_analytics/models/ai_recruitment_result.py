from odoo import models, fields

class AIRecruitmentResult(models.Model):
    _name = 'ai.recruitment.result'
    _description = 'AI Recruitment Match Analysis'
    _order = 'match_score desc'

    job_id = fields.Many2one('hr.job', string='Job Position', required=True)
    applicant_id = fields.Many2one('hr.applicant', string='Applicant', required=True, ondelete='cascade')
    
    match_score = fields.Float(string='Match Score (%)', group_operator='avg')
    bias_flag = fields.Boolean(string='Potential Bias Detected', help="Flagged by AI for review")
    interview_sentiment = fields.Selection([
        ('Positive', 'Positive'),
        ('Neutral', 'Neutral'),
        ('Negative', 'Negative')
    ], string='Interview Sentiment')
    
    analysis_summary = fields.Text(string='Analysis Summary')
    
    company_id = fields.Many2one('res.company', string='Company', related='job_id.company_id', store=True)

    _sql_constraints = [
        ('applicant_uniq', 'unique(applicant_id)', 'Analysis already exists for this applicant.')
    ]
