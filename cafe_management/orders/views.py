from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import transaction
from django.http import JsonResponse
from .models import Order, OrderItem
from .forms import OrderForm, OrderItemFormSet
from customers.models import Customer
from menu.models import MenuItem
from accounts.decorators import cashier_or_above, manager_or_admin_required

@login_required
def order_list(request):
    user = request.user
    if user.is_superuser or user.groups.filter(name__in=['Admin', 'Manager']).exists():
        orders = Order.objects.select_related('customer', 'cashier').all()
    else:
        orders = Order.objects.filter(cashier=user).select_related('customer')
    
    status_filter = request.GET.get('status')
    if status_filter:
        orders = orders.filter(status=status_filter)
    
    return render(request, 'orders/list.html', {'orders': orders, 'status_filter': status_filter})

@login_required
@cashier_or_above
def order_create(request):
    customers = Customer.objects.all()
    menu_items = MenuItem.objects.filter(availability=True).select_related('category')
    
    if request.method == 'POST':
        order_form = OrderForm(request.POST)
        if order_form.is_valid():
            with transaction.atomic():
                order = order_form.save(commit=False)
                order.cashier = request.user
                order.status = 'pending'
                order.save()
                
                formset = OrderItemFormSet(request.POST, instance=order)
                if formset.is_valid():
                    items = formset.save(commit=False)
                    for item in items:
                        item.price = item.menu_item.price
                        item.subtotal = item.price * item.quantity
                        item.save()
                    order.calculate_total()
                    messages.success(request, f'Order #{order.id} created successfully!')
                    return redirect('order_detail', pk=order.pk)
                else:
                    order.delete()
                    messages.error(request, 'Please add at least one valid item.')
    else:
        order_form = OrderForm()
        formset = OrderItemFormSet()
    
    return render(request, 'orders/create.html', {
        'order_form': order_form,
        'formset': formset,
        'customers': customers,
        'menu_items': menu_items,
    })

@login_required
def order_detail(request, pk):
    order = get_object_or_404(Order.objects.select_related('customer', 'cashier'), pk=pk)
    items = order.order_items.select_related('menu_item').all()
    try:
        payment = order.payment
    except:
        payment = None
    return render(request, 'orders/detail.html', {'order': order, 'items': items, 'payment': payment})

@login_required
@cashier_or_above
def order_update_status(request, pk):
    order = get_object_or_404(Order, pk=pk)
    if request.method == 'POST':
        new_status = request.POST.get('status')
        if new_status in ['pending', 'completed', 'cancelled']:
            order.status = new_status
            order.save()
            messages.success(request, f'Order status updated to {new_status}.')
    return redirect('order_detail', pk=pk)

@login_required
@cashier_or_above
def order_delete(request, pk):
    order = get_object_or_404(Order, pk=pk)
    if request.method == 'POST':
        order.delete()
        messages.success(request, 'Order deleted successfully!')
        return redirect('order_list')
    return render(request, 'orders/confirm_delete.html', {'order': order})

def get_menu_item_price(request, pk):
    """AJAX endpoint to get menu item price"""
    try:
        item = MenuItem.objects.get(pk=pk)
        return JsonResponse({'price': float(item.price), 'name': item.name})
    except MenuItem.DoesNotExist:
        return JsonResponse({'error': 'Item not found'}, status=404)
