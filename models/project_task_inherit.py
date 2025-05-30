# -*- coding: utf-8 -*-

from odoo import models, fields, api
from datetime import datetime, timedelta


class ProjectTask(models.Model):
    _inherit = 'project.task'

    customer_phone = fields.Char(string='Số điện thoại khách hàng')
    last_contact_date = fields.Date(string='Ngày liên hệ cuối')
    milestone = fields.Char(string='Mốc quan trọng')
    
    is_overdue = fields.Boolean(string='Quá hạn', compute='_compute_customer_care_status', store=True)
    is_stuck = fields.Boolean(string='Đang bị kẹt', compute='_compute_customer_care_status', store=True)
    is_no_contact = fields.Boolean(string='Không liên hệ', compute='_compute_customer_care_status', store=True)

    @api.depends('date_deadline', 'stage_id', 'last_contact_date', 'date_last_stage_update')
    def _compute_customer_care_status(self):
        today = fields.Date.today()
        for task in self:
            # Tính is_overdue: công việc quá hạn nếu có hạn chót và đã qua ngày đó
            task.is_overdue = task.date_deadline and task.date_deadline < today
            
            # Tính is_stuck: công việc bị kẹt nếu đã ở cùng một giai đoạn hơn 7 ngày
            last_update = task.date_last_stage_update
            if last_update:
                last_update_date = fields.Datetime.from_string(last_update).date()
                task.is_stuck = (today - last_update_date).days > 7
            else:
                task.is_stuck = False
            
            # Tính is_no_contact: không liên hệ nếu đã hơn 5 ngày không liên lạc với khách hàng
            task.is_no_contact = task.last_contact_date and (today - task.last_contact_date).days > 5 or False 