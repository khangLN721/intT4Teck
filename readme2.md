# Customer Service Management - Module Odoo 19

Module quản lý dịch vụ chăm sóc khách hàng toàn diện cho Odoo 19

---

## 📋 Mục lục

- [Giới thiệu](#-giới-thiệu)
- [Tính năng](#-tính-năng)
- [Cài đặt](#-cài-đặt)
- [Cấu hình](#-cấu-hình)
- [Hướng dẫn sử dụng](#-hướng-dẫn-sử-dụng)
- [Cấu trúc Module](#-cấu-trúc-module)
- [Phân quyền](#-phân-quyền)
- [Mô hình dữ liệu](#-mô-hình-dữ-liệu)
- [Tùy chỉnh Module](#-tùy-chỉnh-module)
- [FAQ](#-faq)
- [Troubleshooting](#-troubleshooting)

---

## 🎯 Giới thiệu

**Customer Service Management** là module Odoo 19 giúp doanh nghiệp quản lý toàn bộ quy trình cung cấp dịch vụ cho khách hàng, từ khởi tạo, theo dõi tiến độ, đến phê duyệt các đề xuất thay đổi.

### Giải quyết vấn đề gì?

- ✅ Quản lý tập trung tất cả dịch vụ đang cung cấp
- ✅ Theo dõi công việc và phân công rõ ràng
- ✅ Quy trình phê duyệt chặt chẽ
- ✅ Ghi nhận lịch sử đầy đủ (audit log)
- ✅ Phân quyền bảo mật theo vai trò

### Phù hợp với ai?

- 🏢 Công ty cung cấp dịch vụ IT, bảo trì, tư vấn
- 💼 Doanh nghiệp có nhiều hợp đồng dịch vụ dài hạn
- 👥 Team cần phối hợp đa người
- 📊 Tổ chức yêu cầu quản trị chặt chẽ

---

## ⭐ Tính năng

### 1. Quản lý Dịch vụ (Services)
- Tạo và theo dõi dịch vụ theo khách hàng
- Quản lý vòng đời: Draft → Active → Suspended → Closed
- Phân loại theo Service Type
- Gán người phụ trách và thiết lập thời gian
- Tích hợp Chatter (thảo luận, đính kèm file)

### 2. Quy trình Nghiệp vụ (Business Processes)
- Định nghĩa quy trình chuẩn cho từng dịch vụ
- Sắp xếp thứ tự ưu tiên
- Kích hoạt/vô hiệu hóa linh hoạt
- Liên kết với tasks

### 3. Quản lý Công việc (Tasks)
- Phân công task cho từng thành viên
- Theo dõi trạng thái: To Do → In Progress → Done
- Cảnh báo task quá hạn
- Mức độ ưu tiên: Low/Normal/High/Urgent
- Gắn task với business process

### 4. Đề xuất & Phê duyệt (Proposals)
Yêu cầu phê duyệt cho:
- **Extend**: Gia hạn dịch vụ
- **Suspend**: Tạm dừng dịch vụ
- **Change Scope**: Thay đổi phạm vi
- **Close**: Đóng dịch vụ

Workflow: Draft → Submitted → Approved/Rejected

### 5. Audit Log
- Tự động ghi nhận mọi thay đổi
- Theo dõi ai làm gì, khi nào
- Không thể chỉnh sửa/xóa
- Chỉ Manager xem được

### 6. Cấu hình
- **Service Types**: Phân loại dịch vụ
- **Task Templates**: Mẫu công việc
- **Business Process Templates**: Mẫu quy trình

---

## 📦 Cài đặt

### Yêu cầu
- Odoo 19.0
- Python 3.10+
- Module phụ thuộc: `base`, `mail`

### Các bước

1. **Copy module vào thư mục addons**
```bash
cd /path/to/odoo/addons
cp -r customer_service_management .
```

2. **Restart Odoo**
```bash
sudo systemctl restart odoo
```

3. **Cập nhật Apps List**
- Vào **Settings → General Settings**
- Bật **Developer Mode**
- Vào **Apps → Update Apps List**

4. **Cài đặt**
- Tìm "Customer Service Management"
- Click **Install**

---

## ⚙️ Cấu hình

### Bước 1: Phân quyền người dùng

Vào **Settings → Users & Companies → Users** → Chọn user → Tab **Access Rights**

**Trong phần Customer Service, chọn vai trò:**

| Vai trò | Quyền hạn |
|---------|-----------|
| **Service User** | Xem/Sửa service và task của mình |
| **Service Manager** | Toàn quyền + phê duyệt proposals |

### Bước 2: Cấu hình Service Types (Tùy chọn)

Vào **Customer Service → Cấu hình → Loại dịch vụ**

Tạo các loại dịch vụ phù hợp:
- IT Support
- Cloud Service
- Consulting
- Maintenance
- ...

### Bước 3: Tạo Task Templates (Tùy chọn)

Vào **Customer Service → Cấu hình → Mẫu công việc**

Tạo các template task thường dùng để tái sử dụng.

---

## 📖 Hướng dẫn sử dụng

### Quy trình cơ bản

#### 1. Tạo Service mới (Manager)

**Customer Service → Services → Create**

```
Service Name: Bảo trì Website ABC
Customer: Công ty ABC
Service Type: IT Support
Responsible Person: Nguyễn Văn A
Start Date: 01/01/2026
End Date: 31/12/2026
```

Click **Save** → Click **Activate**

#### 2. Tạo Business Process (Manager)

Trong form Service → Tab **Business Processes** → **Add a line**

```
Name: Kiểm tra hệ thống hàng tuần
Sequence: 10
Is Active: ✓
```

#### 3. Tạo Task (Manager/User)

Tab **Tasks** → **Add a line**

```
Task Name: Backup database
Assigned To: Trần Văn B
Business Process: Kiểm tra hệ thống hàng tuần
Deadline: 31/01/2026
Priority: High
```

#### 4. Thực hiện Task (User)

**Customer Service → Tasks** → Mở task của mình

```
Click "Start" → State: In Progress
... Làm việc ...
Click "Done" → State: Done
```

#### 5. Tạo Proposal (User)

**Customer Service → Proposals → Create**

```
Proposal Title: Gia hạn dịch vụ thêm 6 tháng
Service: Bảo trì Website ABC
Proposal Type: Extend Service
Reason: Khách hàng yêu cầu kéo dài do hiệu quả tốt
New End Date: 30/06/2027
```

Click **Submit**

#### 6. Phê duyệt Proposal (Manager)

**Customer Service → Proposals** → Filter **Submitted**

Mở proposal → Đọc kỹ → Click **Approve** hoặc **Reject**

**Nếu Approve:** Service tự động được gia hạn đến 30/06/2027

#### 7. Xem Audit Log (Manager)

**Customer Service → Audit Logs**

Filter để xem lịch sử theo:
- Model
- User
- Date range

---

## 🗂️ Cấu trúc Module

```
customer_service_management/
├── __init__.py
├── __manifest__.py
├── models/
│   ├── __init__.py
│   ├── service_service.py         # Model chính
│   ├── service_business.py        # Quy trình nghiệp vụ
│   ├── service_task.py            # Task/Công việc
│   ├── service_proposal.py        # Đề xuất
│   ├── service_audit_log.py       # Audit log
│   ├── service_type.py            # Loại dịch vụ
│   ├── service_task_template.py   # Mẫu task
│   └── service_business_template.py
├── security/
│   ├── security.xml               # Groups + Record rules
│   └── ir.model.access.csv        # Access rights
└── views/
    ├── menu.xml
    ├── service_views.xml
    ├── service_business_views.xml
    ├── service_task_views.xml
    ├── service_proposal_views.xml
    ├── service_audit_log_views.xml
    └── service_configuration_views.xml
```

---

## 🔐 Phân quyền

### Service User

**Quyền xem:**
- Service mà mình là `responsible_user_id` HOẶC có task được assign
- Task mà mình là `assigned_user_id` HOẶC thuộc service mình phụ trách
- Proposal liên quan đến service của mình

**Quyền hành động:**
- Tạo/Sửa task của mình
- Tạo/Sửa/Submit proposal
- KHÔNG xem Audit Log

### Service Manager

**Quyền xem:**
- Tất cả Services, Tasks, Proposals, Audit Logs

**Quyền hành động:**
- Toàn quyền tạo/sửa/xóa
- Approve/Reject proposals
- Thay đổi trạng thái service

**📂 Chỉnh sửa phân quyền tại:** `security/security.xml`

---

## 🗄️ Mô hình dữ liệu

### Sơ đồ quan hệ

```
res.partner (Customer)
     │
     │ 1:N
     ↓
service.service ──────────┐
     │                    │
     │ 1:N                │ 1:N
     ↓                    ↓
service.business    service.proposal
     │
     │ 1:N
     ↓
service.task

service.type ─→ service.service (Many2one)

service.audit.log (Log tất cả models)
```

### Các Model chính

#### service.service
| Field | Type | Mô tả |
|-------|------|-------|
| `name` | Char | Tên dịch vụ |
| `customer_id` | Many2one | Khách hàng |
| `service_type_id` | Many2one | Loại dịch vụ |
| `state` | Selection | draft/active/suspended/closed |
| `start_date`, `end_date` | Date | Thời gian |
| `responsible_user_id` | Many2one | Người phụ trách |

**📂 File:** `models/service_service.py`

#### service.task
| Field | Type | Mô tả |
|-------|------|-------|
| `name` | Char | Tên task |
| `service_id` | Many2one | Dịch vụ |
| `business_id` | Many2one | Quy trình nghiệp vụ |
| `assigned_user_id` | Many2one | Người thực hiện |
| `deadline` | Date | Hạn hoàn thành |
| `priority` | Selection | 0-3 (Low→Urgent) |
| `state` | Selection | todo/in_progress/done/cancelled |
| `is_overdue` | Boolean | Quá hạn? |

**📂 File:** `models/service_task.py`

#### service.proposal
| Field | Type | Mô tả |
|-------|------|-------|
| `name` | Char | Tiêu đề |
| `service_id` | Many2one | Dịch vụ |
| `proposal_type` | Selection | extend/suspend/change_scope/close |
| `reason` | Text | Lý do |
| `state` | Selection | draft/submitted/approved/rejected |
| `new_end_date` | Date | Ngày kết thúc mới (extend) |
| `approved_by` | Many2one | Người duyệt |

**📂 File:** `models/service_proposal.py`

---

## 🔄 Workflow

### Service States

```
Draft ──Activate──→ Active ──Suspend──→ Suspended
  ↑                    │                    │
  │                    │                    │ Resume
  │                    ↓                    ↓
  └────Reopen────── Closed ←────Close──────┘
```

**📂 Chỉnh sửa workflow tại:** `models/service_service.py`
- Method: `action_activate()`, `action_suspend()`, `action_resume()`, `action_close()`

### Task States

```
To Do ──Start──→ In Progress ──Done──→ Done
  │                    │
  │ Cancel             │ Cancel
  ↓                    ↓
Cancelled ←────────────┘
  │
  │ Reset
  ↓
To Do
```

**📂 Chỉnh sửa workflow tại:** `models/service_task.py`
- Method: `action_start()`, `action_done()`, `action_cancel()`

### Proposal Workflow

```
Draft ──Submit──→ Submitted ──┬──Approve──→ Approved → Auto Execute
                               │
                               └──Reject───→ Rejected
                                              │
                                              │ Reset
                                              ↓
                                            Draft
```

**📂 Chỉnh sửa workflow tại:** `models/service_proposal.py`
- Method: `action_approve()`, `_execute_approved_action()`

---

## 🎨 Tùy chỉnh Module

### Thêm field mới vào Service

**📂 Chỉnh sửa tại:** `models/service_service.py`

```python
# Thêm vào class ServiceService
contract_value = fields.Float(
    string='Contract Value',
    help='Giá trị hợp đồng'
)
```

**📂 Hiển thị trên view:** `views/service_views.xml`

```xml
<field name="contract_value"/>
```

### Thêm loại Proposal mới

**📂 Chỉnh sửa tại:** `models/service_proposal.py`

```python
proposal_type = fields.Selection([
    ('extend', 'Extend Service'),
    ('suspend', 'Suspend Service'),
    ('change_scope', 'Change Scope'),
    ('close', 'Close Service'),
    ('upgrade', 'Upgrade Service'),  # ← Thêm dòng này
], ...)
```

**📂 Xử lý logic:** Method `_execute_approved_action()`

```python
elif record.proposal_type == 'upgrade':
    # Logic nâng cấp dịch vụ
    pass
```

### Thay đổi Record Rules

**📂 Chỉnh sửa tại:** `security/security.xml`

```xml
<!-- Cho phép User xem tất cả services -->
<record id="service_service_user_rule" model="ir.rule">
    <field name="domain_force">[(1, '=', 1)]</field>
    ...
</record>
```

---

## ❓ FAQ

### 1. Làm sao để User thấy tất cả Services?

**Cách 1:** Gán quyền **Service Manager**

**Cách 2:** Sửa record rule
- **📂 File:** `security/security.xml`
- Đổi domain từ `[('responsible_user_id', '=', user.id)]` → `[(1, '=', 1)]`

### 2. Có thể tự động tạo Task từ Template không?

Hiện chưa có. Bạn có thể thêm button trong `service_business_template.py`:

```python
def action_generate_tasks(self):
    for step in self.step_ids:
        self.env['service.task'].create({
            'name': step.name,
            'service_id': self.service_id.id,
            # ...
        })
```

### 3. Audit Log có thể xóa không?

**KHÔNG** được xóa (theo thiết kế). Chỉ superuser có thể xóa qua database (không khuyến khích).

### 4. Làm sao nhận email khi Proposal được duyệt?

1. Cấu hình SMTP: **Settings → Technical → Email**
2. Vào form Proposal → Click **Follow**

---

## 🛠️ Troubleshooting

### Lỗi: Access Denied

**Nguyên nhân:** Chưa gán quyền cho user

**Giải pháp:** 
- **📂 Kiểm tra:** `security/ir.model.access.csv`
- Gán group `group_service_user` hoặc `group_service_manager`

### Lỗi: Field does not exist

**Nguyên nhân:** Field trong XML không khớp với model Python

**Giải pháp:**
- **📂 Kiểm tra:** `models/service_service.py` - field name phải trùng khớp
- **📂 Kiểm tra:** `views/service_views.xml` - `<field name="..."/>`

### Lỗi: Model not found

**Nguyên nhân:** Chưa import model trong `__init__.py`

**Giải pháp:**
- **📂 Kiểm tra:** `models/__init__.py` - phải có `from . import service_service`

---

## 📄 License

LGPL-3

---

## 👤 Tác giả

**Nguyên Khang**

