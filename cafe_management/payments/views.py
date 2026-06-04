from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Payment
from .forms import PaymentForm
from orders.models import Order
from accounts.decorators import cashier_or_above

@login_required
def payment_list(request):
    payments = Payment.objects.select_related('order__customer').all()
    return render(request, 'payments/list.html', {'payments': payments})

@login_required
@cashier_or_above
def payment_create(request, order_pk):
    order = get_object_or_404(Order, pk=order_pk)
    
    # Check if payment already exists
    if hasattr(order, 'payment'):
        messages.warning(request, 'Payment already processed for this order.')
        return redirect('order_detail', pk=order.pk)
    
    form = PaymentForm(request.POST or None, initial={'amount': order.total_amount})
    if request.method == 'POST' and form.is_valid():
        payment = form.save(commit=False)
        payment.order = order
        payment.save()
        # Mark order as completed
        order.status = 'completed'
        order.save()
        messages.success(request, f'Payment of PKR {payment.amount} processed successfully!')
        return redirect('order_detail', pk=order.pk)
    
    return render(request, 'payments/form.html', {'form': form, 'order': order})

@login_required
def payment_detail(request, pk):
    payment = get_object_or_404(Payment.objects.select_related('order__customer'), pk=pk)
    return render(request, 'payments/detail.html', {'payment': payment})
