from odoo import api, fields, models, _
from odoo.exceptions import UserError

class ServiceService(models.Model):
    """
    Model quản lý dịch vụ khách hàng
    Lưu trữ thông tin dịch vụ, khách hàng, trạng thái và các nghiệp vụ liên quan
    """
    _name = 'service.service'
    _description = 'Customer Service'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'create_date desc'

    name = fields.Char(
        string='Service Name',
        required=True,
        tracking=True,
        help='Tên dịch vụ khách hàng'
    )
    
    customer_id = fields.Many2one(
        'res.partner',
        string='Customer',
        required=True,
        tracking=True,
        domain="[('is_company', '=', True)]",
        help='Khách hàng sử dụng dịch vụ'
    )
    
    description = fields.Text(
        string='Description',
        help='Mô tả chi tiết về dịch vụ'
    )
    
    service_type_id = fields.Many2one(
    'service.type',
    string='Service Type',
    tracking=True,
    help='Loại/danh mục dịch vụ'
    )

    state = fields.Selection([
        ('draft', 'Draft'),
        ('active', 'Active'),
        ('suspended', 'Suspended'),
        ('closed', 'Closed')
    ], string='Status', default='draft', required=True, tracking=True,
       help='Trạng thái dịch vụ: Draft-Nháp, Active-Đang hoạt động, Suspended-Tạm dừng, Closed-Đóng')
    
    start_date = fields.Date(
        string='Start Date',
        default=fields.Date.context_today,
        tracking=True,
        help='Ngày bắt đầu dịch vụ'
    )
    
    end_date = fields.Date(
        string='End Date',
        tracking=True,
        help='Ngày kết thúc dự kiến'
    )
    
    responsible_user_id = fields.Many2one(
        'res.users',
        string='Responsible Person',
        default=lambda self: self.env.user,
        tracking=True,
        required=True,
        help='Người phụ trách chính dịch vụ'
    )
    
    # Relations
    business_ids = fields.One2many(
        'service.business',
        'service_id',
        string='Business Processes',
        help='Các quy trình nghiệp vụ của dịch vụ'
    )
    
    task_ids = fields.One2many(
        'service.task',
        'service_id',
        string='Tasks',
        help='Danh sách công việc của dịch vụ'
    )
    
    proposal_ids = fields.One2many(
        'service.proposal',
        'service_id',
        string='Proposals',
        help='Các đề xuất xử lý liên quan đến dịch vụ'
    )
    
    # Computed fields để thống kê
    task_count = fields.Integer(
        string='Task Count',
        compute='_compute_task_count',
        help='Tổng số task'
    )
    
    business_count = fields.Integer(
        string='Business Count',
        compute='_compute_business_count',
        help='Tổng số quy trình nghiệp vụ'
    )
    
    proposal_count = fields.Integer(
        string='Proposal Count',
        compute='_compute_proposal_count',
        help='Tổng số đề xuất'
    )
    
    @api.depends('task_ids')
    def _compute_task_count(self):
        for record in self:
            record.task_count = len(record.task_ids)
    
    @api.depends('business_ids')
    def _compute_business_count(self):
        for record in self:
            record.business_count = len(record.business_ids)
    
    @api.depends('proposal_ids')
    def _compute_proposal_count(self):
        for record in self:
            record.proposal_count = len(record.proposal_ids)
    
    @api.model_create_multi
    def create(self, vals_list):
        """Override create để ghi audit log khi tạo mới"""
        records = super(ServiceService, self).create(vals_list)
        for record in records:
            record._create_audit_log('create', f'Service created: {record.name}')
        return records
    
    def write(self, vals):
        """Override write để ghi audit log khi cập nhật"""
        old_state = {rec.id: rec.state for rec in self}
        res = super(ServiceService, self).write(vals)
        
        for record in self:
            if 'state' in vals and old_state[record.id] != record.state:
                record._create_audit_log(
                    'state_change',
                    f'State changed from {old_state[record.id]} to {record.state}'
                )
            elif vals:
                changed_fields = ', '.join(vals.keys())
                record._create_audit_log('update', f'Service updated: {changed_fields}')
        
        return res
    
    def unlink(self):
        """Override unlink để ghi audit log trước khi xóa"""
        for record in self:
            record._create_audit_log('delete', f'Service deleted: {record.name}')
        return super(ServiceService, self).unlink()
    
    def _create_audit_log(self, action, description):
        """
        Tạo audit log cho service
        """
        self.env['service.audit.log'].create({
            'model': self._name,
            'record_id': self.id,
            'action': action,
            'description': description,
            'user_id': self.env.user.id,
        })
    
    # Action buttons để thay đổi trạng thái
    def action_activate(self):
        """Kích hoạt dịch vụ"""
        if self.state != 'draft':
            raise UserError(_('Only draft services can be activated.'))
        self.write({'state': 'active'})
    
    def action_suspend(self):
        """Tạm dừng dịch vụ"""
        if self.state != 'active':
            raise UserError(_('Only active services can be suspended.'))
        self.write({'state': 'suspended'})
    
    def action_resume(self):
        """Tiếp tục dịch vụ từ tạm dừng"""
        if self.state != 'suspended':
            raise UserError(_('Only suspended services can be resumed.'))
        self.write({'state': 'active'})
    
    def action_close(self):
        """Đóng dịch vụ"""
        if self.state == 'closed':
            raise UserError(_('Service is already closed.'))
        self.write({'state': 'closed'})
    
    def action_reopen(self):
        """Mở lại dịch vụ đã đóng"""
        if self.state != 'closed':
            raise UserError(_('Only closed services can be reopened.'))
        self.write({'state': 'draft'})
