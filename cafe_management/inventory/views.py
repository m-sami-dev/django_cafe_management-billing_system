from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Supplier, Inventory, Purchase
from .forms import SupplierForm, InventoryForm, PurchaseForm
from accounts.decorators import manager_or_admin_required

# Supplier CRUD
@login_required
@manager_or_admin_required
def supplier_list(request):
    suppliers = Supplier.objects.all()
    return render(request, 'inventory/supplier_list.html', {'suppliers': suppliers})

@login_required
@manager_or_admin_required
def supplier_create(request):
    form = SupplierForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Supplier added successfully!')
        return redirect('supplier_list')
    return render(request, 'inventory/supplier_form.html', {'form': form, 'title': 'Add Supplier'})

@login_required
@manager_or_admin_required
def supplier_update(request, pk):
    supplier = get_object_or_404(Supplier, pk=pk)
    form = SupplierForm(request.POST or None, instance=supplier)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Supplier updated successfully!')
        return redirect('supplier_list')
    return render(request, 'inventory/supplier_form.html', {'form': form, 'title': 'Edit Supplier'})

@login_required
@manager_or_admin_required
def supplier_delete(request, pk):
    supplier = get_object_or_404(Supplier, pk=pk)
    if request.method == 'POST':
        supplier.delete()
        messages.success(request, 'Supplier deleted successfully!')
        return redirect('supplier_list')
    return render(request, 'inventory/supplier_confirm_delete.html', {'supplier': supplier})

# Inventory CRUD
@login_required
@manager_or_admin_required
def inventory_list(request):
    items = Inventory.objects.select_related('supplier').all()
    low_stock = [i for i in items if i.is_low_stock]
    return render(request, 'inventory/inventory_list.html', {'items': items, 'low_stock': low_stock})

@login_required
@manager_or_admin_required
def inventory_create(request):
    form = InventoryForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Inventory item added successfully!')
        return redirect('inventory_list')
    return render(request, 'inventory/inventory_form.html', {'form': form, 'title': 'Add Inventory Item'})

@login_required
@manager_or_admin_required
def inventory_update(request, pk):
    item = get_object_or_404(Inventory, pk=pk)
    form = InventoryForm(request.POST or None, instance=item)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Inventory item updated successfully!')
        return redirect('inventory_list')
    return render(request, 'inventory/inventory_form.html', {'form': form, 'title': 'Edit Inventory Item'})

@login_required
@manager_or_admin_required
def inventory_delete(request, pk):
    item = get_object_or_404(Inventory, pk=pk)
    if request.method == 'POST':
        item.delete()
        messages.success(request, 'Inventory item deleted successfully!')
        return redirect('inventory_list')
    return render(request, 'inventory/inventory_confirm_delete.html', {'item': item})

# Purchase CRUD
@login_required
@manager_or_admin_required
def purchase_list(request):
    purchases = Purchase.objects.select_related('supplier', 'inventory_item').all()
    return render(request, 'inventory/purchase_list.html', {'purchases': purchases})

@login_required
@manager_or_admin_required
def purchase_create(request):
    form = PurchaseForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Purchase recorded and inventory updated!')
        return redirect('purchase_list')
    return render(request, 'inventory/purchase_form.html', {'form': form, 'title': 'Record Purchase'})

@login_required
@manager_or_admin_required
def purchase_delete(request, pk):
    purchase = get_object_or_404(Purchase, pk=pk)
    if request.method == 'POST':
        purchase.delete()
        messages.success(request, 'Purchase record deleted!')
        return redirect('purchase_list')
    return render(request, 'inventory/purchase_confirm_delete.html', {'purchase': purchase})
