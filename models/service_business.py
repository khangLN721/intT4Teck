from odoo import api, fields, models

class ServiceBusiness(models.Model):
    """
    Model quản lý quy trình nghiệp vụ của dịch vụ
    Mỗi dịch vụ có thể có nhiều quy trình nghiệp vụ
    """
    _name = 'service.business'
    _description = 'Service Business Process'
    _order = 'service_id, sequence, id'

    name = fields.Char(
        string='Business Process Name',
        required=True,
        help='Tên quy trình nghiệp vụ'
    )
    
    service_id = fields.Many2one(
        'service.service',
        string='Service',
        required=True,
        ondelete='cascade',
        help='Dịch vụ mà quy trình này thuộc về'
    )
    
    sequence = fields.Integer(
        string='Sequence',
        default=10,
        help='Thứ tự ưu tiên thực hiện quy trình'
    )
    
    description = fields.Text(
        string='Description',
        help='Mô tả chi tiết quy trình nghiệp vụ'
    )
    
    is_active = fields.Boolean(
        string='Active',
        default=True,
        help='Quy trình đang được áp dụng hay không'
    )
    
    # Relation để xem các task thuộc quy trình này
    task_ids = fields.One2many(
        'service.task',
        'business_id',
        string='Related Tasks',
        help='Các task thuộc quy trình này'
    )
    
    task_count = fields.Integer(
        string='Task Count',
        compute='_compute_task_count',
        help='Số lượng task trong quy trình'
    )
    
    @api.depends('task_ids')
    def _compute_task_count(self):
        for record in self:
            record.task_count = len(record.task_ids)
