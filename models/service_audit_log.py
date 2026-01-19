from odoo import api, fields, models

class ServiceAuditLog(models.Model):
    """
    Model ghi nhận lịch sử audit log
    Tất cả các hành động quan trọng đều được ghi lại
    """
    _name = 'service.audit.log'
    _description = 'Service Audit Log'
    _order = 'create_date desc'
    _rec_name = 'description'

    model = fields.Char(
        string='Model',
        required=True,
        index=True,
        help='Model name (service.service, service.task, v.v.)'
    )
    
    record_id = fields.Integer(
        string='Record ID',
        required=True,
        index=True,
        help='ID của record bị thay đổi'
    )
    
    action = fields.Char(
        string='Action',
        required=True,
        help='Loại hành động: create, update, delete, state_change, v.v.'
    )
    
    description = fields.Text(
        string='Description',
        required=True,
        help='Mô tả chi tiết hành động'
    )
    
    user_id = fields.Many2one(
        'res.users',
        string='User',
        required=True,
        default=lambda self: self.env.user,
        help='Người thực hiện hành động'
    )
    
    create_date = fields.Datetime(
        string='Date',
        readonly=True,
        help='Thời gian ghi log'
    )
    
    # Computed field để hiển thị record reference
    record_reference = fields.Char(
        string='Record Reference',
        compute='_compute_record_reference',
        help='Tham chiếu đến record gốc'
    )
    
    @api.depends('model', 'record_id')
    def _compute_record_reference(self):
        for record in self:
            if record.model and record.record_id:
                record.record_reference = f'{record.model},{record.record_id}'
            else:
                record.record_reference = False