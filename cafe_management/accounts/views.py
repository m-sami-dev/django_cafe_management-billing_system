from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate, update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from .forms import LoginForm, CustomPasswordChangeForm

def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    form = LoginForm(request, data=request.POST or None)
    if request.method == 'POST':
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'Welcome back, {user.get_full_name() or user.username}!')
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password.')
    return render(request, 'accounts/login.html', {'form': form})

@login_required
def logout_view(request):
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('login')

@login_required
def dashboard_view(request):
    user = request.user
    context = {'user': user}
    
    if user.is_superuser or user.groups.filter(name='Admin').exists():
        from orders.models import Order
        from customers.models import Customer
        from menu.models import MenuItem
        from inventory.models import Inventory
        from payments.models import Payment
        from django.db.models import Sum
        
        context.update({
            'role': 'admin',
            'total_orders': Order.objects.count(),
            'total_revenue': Payment.objects.aggregate(Sum('amount'))['amount__sum'] or 0,
            'total_customers': Customer.objects.count(),
            'total_menu_items': MenuItem.objects.filter(availability=True).count(),
            'low_stock_count': sum(1 for i in Inventory.objects.all() if i.is_low_stock),
            'recent_orders': Order.objects.select_related('customer', 'cashier')[:5],
            'pending_orders': Order.objects.filter(status='pending').count(),
            'completed_orders': Order.objects.filter(status='completed').count(),
        })
    elif user.groups.filter(name='Manager').exists():
        from inventory.models import Inventory, Supplier, Purchase
        from orders.models import Order
        from payments.models import Payment
        from django.db.models import Sum
        
        context.update({
            'role': 'manager',
            'total_inventory': Inventory.objects.count(),
            'low_stock_items': [i for i in Inventory.objects.all() if i.is_low_stock],
            'low_stock_count': sum(1 for i in Inventory.objects.all() if i.is_low_stock),
            'total_suppliers': Supplier.objects.count(),
            'total_orders': Order.objects.count(),
            'total_revenue': Payment.objects.aggregate(Sum('amount'))['amount__sum'] or 0,
            'recent_purchases': Purchase.objects.select_related('supplier', 'inventory_item')[:5],
        })
    elif user.groups.filter(name='Cashier').exists():
        from orders.models import Order
        from payments.models import Payment
        from django.db.models import Sum
        today = timezone.now().date()
        
        context.update({
            'role': 'cashier',
            'today_orders': Order.objects.filter(cashier=user, order_date__date=today).count(),
            'today_revenue': Payment.objects.filter(
                order__cashier=user, payment_date__date=today
            ).aggregate(Sum('amount'))['amount__sum'] or 0,
            'recent_orders': Order.objects.filter(cashier=user).select_related('customer')[:8],
            'pending_orders': Order.objects.filter(cashier=user, status='pending').count(),
        })
    
    return render(request, 'accounts/dashboard.html', context)

@login_required
def change_password_view(request):
    form = CustomPasswordChangeForm(request.user, request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.save()
        update_session_auth_hash(request, user)
        messages.success(request, 'Password changed successfully!')
        return redirect('dashboard')
    return render(request, 'accounts/change_password.html', {'form': form})
