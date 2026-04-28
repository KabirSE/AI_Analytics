from odoo import models, api


class AIAttritionResult(models.Model):
    _name = 'ai.attrition.result'
    _inherit = ['ai.attrition.result', 'mail.activity.mixin']

    @api.model_create_multi
    def create(self, vals_list):
        records = super().create(vals_list)
        self.env['ai.action.rule'].sudo()._check_rules(records)
        return records


class AIPerformanceResult(models.Model):
    _name = 'ai.performance.result'
    _inherit = ['ai.performance.result', 'mail.activity.mixin']

    @api.model_create_multi
    def create(self, vals_list):
        records = super().create(vals_list)
        self.env['ai.action.rule'].sudo()._check_rules(records)
        return records
