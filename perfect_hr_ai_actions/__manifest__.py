# -*- coding: utf-8 -*-
{
    'name': 'Perfect HR - AI Actions',
    'version': '18.0.1.0.0',
    'category': 'Human Resources/Automation',
    'summary': 'Automated actions triggered by AI insights',
    'description': """
        Rule engine to trigger HR actions based on AI Analytics data.
        - Auto-schedule meetings for high attrition risk
        - Send alerts for burnout detection
        - Create training activities for skill gaps
    """,
    'author': 'Antigravity',
    'website': 'https://www.example.com',
    'depends': ['perfect_hr_ai_analytics', 'mail'],
    'data': [
        'security/ir.model.access.csv',
        'views/ai_action_rule_views.xml',
        'data/default_rules.xml',
    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}
