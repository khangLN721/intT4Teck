from odoo import api, fields, models, _
from odoo.exceptions import UserError

class ServiceTask(models.Model):
    """
    Model quản lý công việc/task của dịch vụ
    Mỗi task được gán cho một user và có deadline
    """
    _name = 'service.task'
    _description = 'Service Task'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'deadline asc, priority desc, id desc'

    name = fields.Char(
        string='Task Name',
        required=True,
        tracking=True,
        help='Tên công việc cần thực hiện'
    )
    
    service_id = fields.Many2one(
        'service.service',
        string='Service',
        required=True,
        ondelete='cascade',
        tracking=True,
        help='Dịch vụ mà task này thuộc về'
    )
    
    business_id = fields.Many2one(
        'service.business',
        string='Business Process',
        domain="[('service_id', '=', service_id)]",
        help='Quy trình nghiệp vụ liên quan'
    )
    
    assigned_user_id = fields.Many2one(
        'res.users',
        string='Assigned To',
        required=True,
        default=lambda self: self.env.user,
        tracking=True,
        help='Người được giao nhiệm vụ'
    )
    
    deadline = fields.Date(
        string='Deadline',
        tracking=True,
        help='Hạn hoàn thành công việc'
    )
    
    priority = fields.Selection([
        ('0', 'Low'),
        ('1', 'Normal'),
        ('2', 'High'),
        ('3', 'Urgent')
    ], string='Priority', default='1', help='Mức độ ưu tiên')
    
    state = fields.Selection([
        ('todo', 'To Do'),
        ('in_progress', 'In Progress'),
        ('done', 'Done'),
        ('cancelled', 'Cancelled')
    ], string='Status', default='todo', required=True, tracking=True,
       help='Trạng thái task')
    
    description = fields.Text(
        string='Description',
        help='Mô tả chi tiết công việc'
    )
    
    notes = fields.Text(
        string='Notes',
        help='Ghi chú trong quá trình thực hiện'
    )
    
    # Computed field
    is_overdue = fields.Boolean(
        string='Is Overdue',
        compute='_compute_is_overdue',
        help='Task đã quá hạn chưa'
    )
    
    @api.depends('deadline', 'state')
    def _compute_is_overdue(self):
        today = fields.Date.context_today(self)
        for record in self:
            record.is_overdue = (
                record.deadline and 
                record.deadline < today and 
                record.state not in ['done', 'cancelled']
            )
    
    @api.model_create_multi
    def create(self, vals_list):
        """Ghi audit log khi tạo task"""
        records = super(ServiceTask, self).create(vals_list)
        for record in records:
            record._create_audit_log('create', f'Task created: {record.name}')
        return records
    
    def write(self, vals):
        """Ghi audit log khi thay đổi trạng thái"""
        old_state = {rec.id: rec.state for rec in self}
        res = super(ServiceTask, self).write(vals)
        
        for record in self:
            if 'state' in vals and old_state[record.id] != record.state:
                record._create_audit_log(
                    'state_change',
                    f'Task state changed from {old_state[record.id]} to {record.state}'
                )
        
        return res
    
    def _create_audit_log(self, action, description):
        """Tạo audit log cho task"""
        self.env['service.audit.log'].create({
            'model': self._name,
            'record_id': self.id,
            'action': action,
            'description': description,
            'user_id': self.env.user.id,
        })
    
    # Action buttons
    def action_start(self):
        """Bắt đầu thực hiện task"""
        if self.state != 'todo':
            raise UserError(_('Only "To Do" tasks can be started.'))
        self.write({'state': 'in_progress'})
    
    def action_done(self):
        """Hoàn thành task"""
        if self.state not in ['todo', 'in_progress']:
            raise UserError(_('Only "To Do" or "In Progress" tasks can be marked as done.'))
        self.write({'state': 'done'})
    
    def action_cancel(self):
        """Hủy task"""
        if self.state == 'done':
            raise UserError(_('Completed tasks cannot be cancelled.'))
        self.write({'state': 'cancelled'})
    
    def action_reset(self):
        """Reset task về To Do"""
        self.write({'state': 'todo'})
