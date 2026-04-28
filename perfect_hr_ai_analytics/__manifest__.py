# -*- coding: utf-8 -*-
{
    'name': 'Perfect HR - AI Analytics',
    'version': '18.0.1.0.0',
    'category': 'Human Resources/Analytics',
    'summary': 'AI-driven analytics storage and dashboards',
    'description': """
        Visualizes AI insights for HR.
        Features:
        - Attrition Prediction Dashboards
        - Recruitment Matching Scores
        - Performance Analytics
        - Skill Gap Analysis
        - Executive Summaries
    """,
    'author': 'Antigravity',
    'website': 'https://www.example.com',
    'depends': ['perfect_hr_aihr_connector', 'hr_recruitment', 'hr_skills', 'perfect_hr_ai_security'],
    'data': [
        'security/ir.model.access.csv',
        'security/ai_security_rules.xml',
        'views/ai_attrition_result_views.xml',
        'views/ai_recruitment_result_views.xml',
        'views/ai_performance_result_views.xml',
        'views/ai_skillgap_result_views.xml',
        'views/dashboard_views.xml',
        'views/ai_analytics_menu.xml',
        'views/executive_dashboard_view.xml',
        'data/scheduler_data.xml',
        'data/server_actions.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}
