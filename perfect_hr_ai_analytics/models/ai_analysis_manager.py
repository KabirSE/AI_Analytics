import json
import logging
import random
from datetime import date

from odoo import api, models

_logger = logging.getLogger(__name__)

class AIAnalysisManager(models.TransientModel):
    _name = 'ai.analysis.manager'
    _description = 'AI Analysis Orchestrator'

    @api.model
    def run_attrition_analysis(self):
        """ Daily Attrition Analysis """
        _logger.info("Starting Daily Attrition Analysis")
        # 1. Fetch eligible employees (e.g. active, not terminated)
        employees = self.env['hr.employee'].search([('active', '=', True)])
        if not employees:
            return

        # 2. Prepare Payload
        # Simply sending basic tracking info for mock
        payload = [{'id': emp.id, 'name': emp.name, 'job_id': emp.job_id.id} for emp in employees]

        # 3. Call AI API
        connector = self.env['aihr.connector']
        results = connector.fetch_attrition_analysis(payload)

        # 4. Store Results
        if isinstance(results, list):
            vals_list = []
            today = date.today()
            for res in results:
                employee_id = res.get('employee_id')
                if not employee_id:
                    _logger.warning("Skipping attrition payload row without employee_id: %s", res)
                    continue

                employee = self.env['hr.employee'].browse(employee_id)
                if not employee.exists():
                    _logger.warning("Skipping attrition payload row for unknown employee_id=%s", employee_id)
                    continue

                # Check for duplicate same day
                existing = self.env['ai.attrition.result'].search([
                    ('employee_id', '=', employee_id),
                    ('analysis_date', '=', today)
                ], limit=1)
                
                if existing:
                    continue
                    
                vals_list.append({
                    'employee_id': employee_id,
                    'analysis_date': today,
                    'risk_score': res.get('risk_score', 0.0),
                    # risk_level is computed from risk_score and should not be written directly.
                    'key_factors': json.dumps(res.get('key_factors', [])),
                    'recommended_actions': json.dumps(res.get('recommended_actions', []))
                })
            
            if vals_list:
                self.env['ai.attrition.result'].create(vals_list)
                _logger.info(f"Created {len(vals_list)} attrition records.")

    @api.model
    def run_recruitment_analysis(self, job_id=None):
        """ On Demand Recruitment Analysis """
        _logger.info(f"Starting Recruitment Analysis for Job {job_id}")
        domain = []
        if job_id:
            domain = [('job_id', '=', job_id)]
        
        applicants = self.env['hr.applicant'].search(domain)
        if not applicants:
            return
            
        # Mock Logic to create results
        vals_list = []
        for app in applicants:
            if not app.job_id:
                continue

            # Check existing
            if self.env['ai.recruitment.result'].search_count([('applicant_id', '=', app.id)]):
                continue
                
            vals_list.append({
                'job_id': app.job_id.id,
                'applicant_id': app.id,
                'match_score': random.randint(50, 99),
                'interview_sentiment': random.choice(['Positive', 'Neutral', 'Negative']),
                'bias_flag': random.choice([True, False])
            })
            
        if vals_list:
            self.env['ai.recruitment.result'].create(vals_list)

    @api.model
    def run_performance_analysis(self):
        """ Monthly Performance Analysis """
        _logger.info("Starting Performance Analysis")
        # Mock implementation similar to attrition
        pass

    @api.model
    def run_skillgap_analysis(self):
        """ Quarterly Skill Gap Analysis """
        _logger.info("Starting Skill Gap Analysis")
        pass
