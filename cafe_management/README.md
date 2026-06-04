# ☕ Cafe Shop Management & Billing System
**Django 5 | SQLite | Bootstrap 5**

## Quick Start

```bash
# 1. Install Django
pip install django

# 2. Apply migrations
python manage.py makemigrations
python manage.py migrate

# 3. Create superuser
python manage.py createsuperuser

# 4. Load demo data & roles
python manage.py setup_roles

# 5. Run server
python manage.py runserver
```

Open: http://127.0.0.1:8000/

## Demo Login Credentials

| Role       | Username     | Password     |
|------------|-------------|--------------|
| Superuser  | admin        | admin123     |
| Admin      | admin_user   | admin123     |
| Manager    | manager1     | manager123   |
| Cashier    | cashier1     | cashier123   |

## Role Permissions

| Feature              | Admin | Manager | Cashier |
|----------------------|-------|---------|---------|
| Dashboard            | ✅    | ✅      | ✅      |
| Orders (Create)      | ✅    | ✅      | ✅      |
| Orders (View All)    | ✅    | ✅      | Own     |
| Customers            | ✅    | ✅      | ✅      |
| Payments             | ✅    | ✅      | ✅      |
| Menu Items           | ✅    | ✅      | View    |
| Categories           | ✅    | ✅      | View    |
| Inventory            | ✅    | ✅      | ❌      |
| Suppliers            | ✅    | ✅      | ❌      |
| Purchases            | ✅    | ✅      | ❌      |
| Employees            | ✅    | ❌      | ❌      |
| Reports              | ✅    | ✅      | ❌      |
| Admin Panel          | ✅    | ❌      | ❌      |

## Project Structure

```
cafe_management/
├── accounts/         # Auth, roles, dashboard
├── employees/        # Employee CRUD
├── menu/             # Categories + Menu Items
├── customers/        # Customer management
├── orders/           # Orders + Order Items
├── payments/         # Payment processing
├── inventory/        # Inventory + Suppliers + Purchases
├── reports/          # Sales, Inventory, Menu reports
├── templates/        # All HTML templates
└── static/css/       # Custom styles
```

## Color Palette
- Primary:    #6F4E37 (Coffee Brown)
- Secondary:  #C4A484 (Light Coffee)
- Accent:     #D4AF37 (Gold)
- Background: #F8F5F2
