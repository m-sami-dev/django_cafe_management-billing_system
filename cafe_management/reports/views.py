from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.db.models import Sum, Count, Avg
from django.utils import timezone
from datetime import timedelta, date
import json
from orders.models import Order
from payments.models import Payment
from customers.models import Customer
from inventory.models import Inventory
from menu.models import MenuItem
from accounts.decorators import manager_or_admin_required

@login_required
@manager_or_admin_required
def sales_report(request):
    today = timezone.now().date()
    # Last 7 days
    last_7 = today - timedelta(days=6)
    
    # Daily sales for chart
    daily_sales = []
    daily_labels = []
    for i in range(6, -1, -1):
        day = today - timedelta(days=i)
        amount = Payment.objects.filter(payment_date__date=day).aggregate(Sum('amount'))['amount__sum'] or 0
        daily_sales.append(float(amount))
        daily_labels.append(day.strftime('%b %d'))
    
    # Payment method breakdown
    method_data = Payment.objects.values('payment_method').annotate(
        total=Sum('amount'), count=Count('id')
    ).order_by('-total')
    
    # Monthly revenue (last 6 months)
    monthly_data = []
    monthly_labels = []
    for i in range(5, -1, -1):
        month_start = (today.replace(day=1) - timedelta(days=i*28)).replace(day=1)
        if month_start.month == 12:
            month_end = month_start.replace(year=month_start.year+1, month=1, day=1) - timedelta(days=1)
        else:
            month_end = month_start.replace(month=month_start.month+1, day=1) - timedelta(days=1)
        amount = Payment.objects.filter(
            payment_date__date__gte=month_start,
            payment_date__date__lte=month_end
        ).aggregate(Sum('amount'))['amount__sum'] or 0
        monthly_data.append(float(amount))
        monthly_labels.append(month_start.strftime('%b %Y'))
    
    # Summary stats
    total_revenue = Payment.objects.aggregate(Sum('amount'))['amount__sum'] or 0
    today_revenue = Payment.objects.filter(payment_date__date=today).aggregate(Sum('amount'))['amount__sum'] or 0
    total_orders = Order.objects.count()
    completed_orders = Order.objects.filter(status='completed').count()
    avg_order = Payment.objects.aggregate(Avg('amount'))['amount__avg'] or 0
    
    context = {
        'daily_labels': json.dumps(daily_labels),
        'daily_sales': json.dumps(daily_sales),
        'monthly_labels': json.dumps(monthly_labels),
        'monthly_data': json.dumps(monthly_data),
        'method_data': method_data,
        'total_revenue': total_revenue,
        'today_revenue': today_revenue,
        'total_orders': total_orders,
        'completed_orders': completed_orders,
        'avg_order': avg_order,
    }
    return render(request, 'reports/sales.html', context)

@login_required
@manager_or_admin_required
def inventory_report(request):
    items = Inventory.objects.select_related('supplier').all()
    low_stock = [i for i in items if i.is_low_stock]
    total_value = sum(float(i.quantity) for i in items)
    
    context = {
        'items': items,
        'low_stock': low_stock,
        'total_items': items.count(),
        'low_stock_count': len(low_stock),
        'total_quantity': total_value,
    }
    return render(request, 'reports/inventory.html', context)

@login_required
@manager_or_admin_required
def menu_report(request):
    from orders.models import OrderItem
    # Top selling items
    top_items = OrderItem.objects.values(
        'menu_item__name', 'menu_item__category__name'
    ).annotate(
        total_qty=Sum('quantity'),
        total_revenue=Sum('subtotal')
    ).order_by('-total_qty')[:10]
    
    # Category breakdown
    cat_sales = OrderItem.objects.values(
        'menu_item__category__name'
    ).annotate(
        total=Sum('subtotal'),
        count=Sum('quantity')
    ).order_by('-total')
    
    cat_labels = json.dumps([c['menu_item__category__name'] for c in cat_sales])
    cat_data = json.dumps([float(c['total']) for c in cat_sales])
    
    context = {
        'top_items': top_items,
        'cat_sales': cat_sales,
        'cat_labels': cat_labels,
        'cat_data': cat_data,
    }
    return render(request, 'reports/menu.html', context)
