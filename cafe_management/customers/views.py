from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Customer
from .forms import CustomerForm
from accounts.decorators import cashier_or_above

@login_required
@cashier_or_above
def customer_list(request):
    q = request.GET.get('q', '')
    customers = Customer.objects.all()
    if q:
        customers = customers.filter(Q(name__icontains=q) | Q(phone__icontains=q))
    return render(request, 'customers/list.html', {'customers': customers, 'q': q})

@login_required
@cashier_or_above
def customer_create(request):
    form = CustomerForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        customer = form.save()
        messages.success(request, f'Customer {customer.name} added successfully!')
        next_url = request.GET.get('next')
        if next_url:
            return redirect(next_url)
        return redirect('customer_list')
    return render(request, 'customers/form.html', {'form': form, 'title': 'Add Customer'})

@login_required
@cashier_or_above
def customer_update(request, pk):
    customer = get_object_or_404(Customer, pk=pk)
    form = CustomerForm(request.POST or None, instance=customer)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Customer updated successfully!')
        return redirect('customer_list')
    return render(request, 'customers/form.html', {'form': form, 'title': 'Edit Customer'})

@login_required
@cashier_or_above
def customer_delete(request, pk):
    customer = get_object_or_404(Customer, pk=pk)
    if request.method == 'POST':
        customer.delete()
        messages.success(request, 'Customer deleted successfully!')
        return redirect('customer_list')
    return render(request, 'customers/confirm_delete.html', {'customer': customer})

@login_required
@cashier_or_above
def customer_detail(request, pk):
    customer = get_object_or_404(Customer, pk=pk)
    orders = customer.orders.select_related('cashier').all()
    return render(request, 'customers/detail.html', {'customer': customer, 'orders': orders})
