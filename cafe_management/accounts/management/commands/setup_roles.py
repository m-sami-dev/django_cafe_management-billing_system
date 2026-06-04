"""
Management command to set up roles (Groups) and create demo users.
Run: python manage.py setup_roles
"""
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User, Group, Permission
from django.contrib.contenttypes.models import ContentType


class Command(BaseCommand):
    help = 'Creates user groups (Admin, Manager, Cashier) and demo users'

    def handle(self, *args, **options):
        self.stdout.write('Setting up roles and groups...')

        # Create groups
        admin_group, _ = Group.objects.get_or_create(name='Admin')
        manager_group, _ = Group.objects.get_or_create(name='Manager')
        cashier_group, _ = Group.objects.get_or_create(name='Cashier')

        self.stdout.write(self.style.SUCCESS('Groups created: Admin, Manager, Cashier'))

        # --- Demo Users ---

        # Admin user
        if not User.objects.filter(username='admin_user').exists():
            admin = User.objects.create_user(
                username='admin_user', password='admin123',
                first_name='Admin', last_name='User', email='admin@cafe.com'
            )
            admin.groups.add(admin_group)
            self.stdout.write(self.style.SUCCESS('Created admin_user (password: admin123)'))

        # Manager user
        if not User.objects.filter(username='manager1').exists():
            manager = User.objects.create_user(
                username='manager1', password='manager123',
                first_name='Sara', last_name='Ahmed', email='sara@cafe.com'
            )
            manager.groups.add(manager_group)
            self.stdout.write(self.style.SUCCESS('Created manager1 (password: manager123)'))

        # Cashier user
        if not User.objects.filter(username='cashier1').exists():
            cashier = User.objects.create_user(
                username='cashier1', password='cashier123',
                first_name='Ali', last_name='Hassan', email='ali@cafe.com'
            )
            cashier.groups.add(cashier_group)
            self.stdout.write(self.style.SUCCESS('Created cashier1 (password: cashier123)'))

        # --- Demo Data ---
        self.stdout.write('Creating demo data...')

        # Categories
        from menu.models import Category, MenuItem
        cats = {
            'Hot Beverages': 'Coffee, tea and hot drinks',
            'Cold Beverages': 'Cold coffee, smoothies, juices',
            'Snacks': 'Light bites and snacks',
            'Desserts': 'Cakes, pastries and sweets',
        }
        cat_objects = {}
        for name, desc in cats.items():
            cat, _ = Category.objects.get_or_create(name=name, defaults={'description': desc})
            cat_objects[name] = cat

        # Menu items
        menu_items = [
            (cat_objects['Hot Beverages'], 'Espresso', 'Strong Italian espresso shot', 150),
            (cat_objects['Hot Beverages'], 'Cappuccino', 'Espresso with steamed milk foam', 250),
            (cat_objects['Hot Beverages'], 'Latte', 'Espresso with steamed milk', 280),
            (cat_objects['Hot Beverages'], 'Green Tea', 'Premium green tea', 180),
            (cat_objects['Cold Beverages'], 'Iced Coffee', 'Cold brewed coffee over ice', 300),
            (cat_objects['Cold Beverages'], 'Mango Smoothie', 'Fresh mango blend', 350),
            (cat_objects['Cold Beverages'], 'Cold Brew', 'Slow-steeped cold brew coffee', 320),
            (cat_objects['Snacks'], 'Croissant', 'Buttery flaky croissant', 200),
            (cat_objects['Snacks'], 'Club Sandwich', 'Triple-decker club sandwich', 450),
            (cat_objects['Snacks'], 'Samosa (2 pcs)', 'Crispy vegetable samosas', 120),
            (cat_objects['Desserts'], 'Chocolate Brownie', 'Rich chocolate brownie', 220),
            (cat_objects['Desserts'], 'Cheesecake Slice', 'New York style cheesecake', 350),
        ]
        for cat, name, desc, price in menu_items:
            MenuItem.objects.get_or_create(
                name=name, category=cat,
                defaults={'description': desc, 'price': price, 'availability': True}
            )

        # Suppliers
        from inventory.models import Supplier, Inventory
        suppliers_data = [
            ('Karachi Coffee Importers', '0300-1234567', 'Plot 45, SITE Area, Karachi', 'info@kcicoffee.com'),
            ('Fresh Dairy Supplies', '0321-9876543', 'Gulshan-e-Iqbal Block 13, Karachi', 'dairy@fresh.com'),
            ('Bakery Wholesale Hub', '0333-5551234', 'Jodia Bazar, Karachi', None),
        ]
        sup_objects = []
        for name, phone, address, email in suppliers_data:
            sup, _ = Supplier.objects.get_or_create(
                name=name, defaults={'phone': phone, 'address': address, 'email': email}
            )
            sup_objects.append(sup)

        # Inventory items
        inv_items = [
            ('Coffee Beans (Arabica)', 5, 'kg', 10, sup_objects[0]),
            ('Milk (Full Fat)', 8, 'l', 15, sup_objects[1]),
            ('Sugar', 3, 'kg', 5, sup_objects[2]),
            ('Tea Bags', 50, 'pcs', 100, sup_objects[0]),
            ('Cream', 2, 'l', 5, sup_objects[1]),
            ('Butter', 1, 'kg', 3, sup_objects[1]),
            ('Flour', 12, 'kg', 10, sup_objects[2]),
        ]
        for item_name, qty, unit, min_stock, supplier in inv_items:
            Inventory.objects.get_or_create(
                item_name=item_name,
                defaults={'quantity': qty, 'unit': unit, 'minimum_stock': min_stock, 'supplier': supplier}
            )

        # Employees
        from employees.models import Employee
        from datetime import date
        emp_data = [
            ('EMP001', 'Zara Khan', '0300-1111111', 85000, 'manager', date(2022, 3, 1)),
            ('EMP002', 'Ali Hassan', '0300-2222222', 45000, 'cashier', date(2023, 1, 15)),
            ('EMP003', 'Usman Raza', '0300-3333333', 50000, 'chef', date(2022, 6, 10)),
            ('EMP004', 'Fatima Noor', '0300-4444444', 40000, 'waiter', date(2023, 5, 20)),
        ]
        for eid, name, phone, salary, pos, jdate in emp_data:
            Employee.objects.get_or_create(
                employee_id=eid,
                defaults={'name': name, 'phone': phone, 'salary': salary, 'position': pos, 'joining_date': jdate}
            )

        # Customers
        from customers.models import Customer
        cust_data = [
            ('Ahmed Siddiqui', '0311-1234567', 'ahmed@email.com'),
            ('Nadia Malik', '0322-9876543', 'nadia@email.com'),
            ('Bilal Qureshi', '0333-1112223', None),
        ]
        for name, phone, email in cust_data:
            Customer.objects.get_or_create(phone=phone, defaults={'name': name, 'email': email})

        self.stdout.write(self.style.SUCCESS('\n✅ Setup complete! Demo users:'))
        self.stdout.write('  Superuser:  (set via createsuperuser)')
        self.stdout.write('  Admin:      admin_user / admin123')
        self.stdout.write('  Manager:    manager1 / manager123')
        self.stdout.write('  Cashier:    cashier1 / cashier123')
