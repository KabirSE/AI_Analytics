import requests
import json
import time
import logging
from odoo import models, api, _
from odoo.exceptions import UserError

_logger = logging.getLogger(__name__)

class AIHRConnector(models.AbstractModel):
    _name = 'aihr.connector'
    _description = 'AI HR Connector Helper'

    @api.model
    def _get_config(self):
        config = self.env['aihr.config'].search(
            [('company_id', '=', self.env.company.id)],
            order='active desc, id desc',
            limit=1,
        )
        if not config:
            raise UserError(_("No AI HR Configuration found for this company."))
        return config

    @api.model
    def _send_request(self, endpoint, method='GET', payload=None):
        config = self._get_config()
        url = f"{config.api_base_url.rstrip('/')}/{endpoint.lstrip('/')}"
        headers = {
            'Content-Type': 'application/json',
            'Authorization': f"Bearer {config.api_key}",
        }
        if config.tenant_id:
            headers['X-Tenant-ID'] = config.tenant_id
        
        start_time = time.time()
        status = 'success'
        response_text = ""
        status_code = 0
        
        try:
            if method == 'GET':
                response = requests.get(url, headers=headers, params=payload, timeout=config.timeout_seconds)
            elif method == 'POST':
                response = requests.post(url, headers=headers, json=payload, timeout=config.timeout_seconds)
            else:
                raise ValueError(f"Unsupported method: {method}")
                
            status_code = response.status_code
            response_text = response.text
            
            if not response.ok:
                status = 'failed'
                _logger.error(f"AI HR API Error: {status_code} - {response_text}")

        except Exception as e:
            status = 'error'
            status_code = 500
            response_text = str(e)
            _logger.exception("AI HR Connection Failed")
        
        finally:
            execution_time = time.time() - start_time
            # Log the request
            self.env['aihr.request.log'].create({
                'endpoint': endpoint,
                'method': method,
                'status_code': str(status_code),
                'request_payload': json.dumps(payload) if payload else '',
                'response_payload': response_text[:10000], # Truncate if too long
                'execution_time': execution_time,
                'status': status
            })

        if status != 'success':
            return {'error': response_text, 'status': status_code}
            
        try:
            return response.json()
        except:
            return {'error': 'Invalid JSON response', 'body': response_text}

    @api.model
    def fetch_attrition_analysis(self, employees_data):
        """
        Send employee data to AI HR and get attrition risk.
        Expected format of return:
        [
            {
                "employee_id": "ID123", # We need to map this back to Odoo ID? 
                                        # Or we send Odoo ID and get it back.
                "risk_score": 0.85,
                "risk_level": "High",
                ...
            }, ...
        ]
        """
        # Mock Response for Development as per implementation plan
        # In production this would call self._send_request('attrition/predict', 'POST', employees_data)
        
        return self._mock_attrition_response(employees_data)

    def _mock_attrition_response(self, employees_data):
        """ Generate dummy data for testing """
        results = []
        import random
        for emp in employees_data:
            risk = random.random()
            results.append({
                'employee_id': emp.get('id'), # Assumes we sent ID
                'risk_score': risk,
                'risk_level': 'High' if risk > 0.7 else 'Medium' if risk > 0.3 else 'Low',
                'key_factors': ['Long Commute', 'Low Salary'] if risk > 0.5 else [],
                'recommended_actions': ['Hike', 'Remote Work'] if risk > 0.5 else []
            })
        return results
