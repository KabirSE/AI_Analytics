# -*- coding: utf-8 -*-
{
    'name': 'Perfect HR - AI HR Connector',
    'version': '18.0.1.0.0',
    'category': 'Human Resources',
    'summary': 'Integration bridge between Perfect HR and AI HR Platform',
    'description': """
        This module establishes the connection to the external AI HR platform.
        It handles:
        - API Authentication
        - Data Synchronization
        - Request Logging
        - Connection Configuration
    """,
    'author': 'Antigravity',
    'website': 'https://www.example.com',
    'depends': ['base', 'hr', 'mail', 'perfect_hr_ai_security'],
    'data': [
        'security/ir.model.access.csv',
        'data/sequence_data.xml',
        'views/aihr_config_views.xml',
        'views/aihr_request_log_views.xml',
    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}
