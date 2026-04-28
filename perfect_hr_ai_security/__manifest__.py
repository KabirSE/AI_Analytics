# -*- coding: utf-8 -*-
{
    'name': 'Perfect HR - AI Security',
    'version': '18.0.1.0.0',
    'category': 'Human Resources/Security',
    'summary': 'Security rules and access control for AI modules',
    'description': """
        Centralized security management for Perfect HR AI ecosystem.
        - Define User Groups (User, Manager, Admin)
        - Record Rules for multi-company and sensitivity levels
        - Field masking configuration
    """,
    'author': 'Antigravity',
    'website': 'https://www.example.com',
    'depends': ['base', 'hr'],
    'data': [
        'security/ai_security_groups.xml',
        'security/ir.model.access.csv',
    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}
