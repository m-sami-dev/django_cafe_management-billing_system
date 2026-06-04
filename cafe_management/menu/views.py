from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Category, MenuItem
from .forms import CategoryForm, MenuItemForm
from accounts.decorators import admin_required, manager_or_admin_required

# Category Views
@login_required
@manager_or_admin_required
def category_list(request):
    categories = Category.objects.prefetch_related('menu_items').all()
    return render(request, 'menu/category_list.html', {'categories': categories})

@login_required
@manager_or_admin_required
def category_create(request):
    form = CategoryForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Category added successfully!')
        return redirect('category_list')
    return render(request, 'menu/category_form.html', {'form': form, 'title': 'Add Category'})

@login_required
@manager_or_admin_required
def category_update(request, pk):
    category = get_object_or_404(Category, pk=pk)
    form = CategoryForm(request.POST or None, instance=category)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Category updated successfully!')
        return redirect('category_list')
    return render(request, 'menu/category_form.html', {'form': form, 'title': 'Edit Category'})

@login_required
@manager_or_admin_required
def category_delete(request, pk):
    category = get_object_or_404(Category, pk=pk)
    if request.method == 'POST':
        category.delete()
        messages.success(request, 'Category deleted successfully!')
        return redirect('category_list')
    return render(request, 'menu/category_confirm_delete.html', {'category': category})

# MenuItem Views
@login_required
def menu_item_list(request):
    items = MenuItem.objects.select_related('category').all()
    categories = Category.objects.all()
    cat_filter = request.GET.get('category')
    if cat_filter:
        items = items.filter(category_id=cat_filter)
    return render(request, 'menu/item_list.html', {
        'items': items, 'categories': categories, 'selected_cat': cat_filter
    })

@login_required
@manager_or_admin_required
def menu_item_create(request):
    form = MenuItemForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Menu item added successfully!')
        return redirect('menu_item_list')
    return render(request, 'menu/item_form.html', {'form': form, 'title': 'Add Menu Item'})

@login_required
@manager_or_admin_required
def menu_item_update(request, pk):
    item = get_object_or_404(MenuItem, pk=pk)
    form = MenuItemForm(request.POST or None, instance=item)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Menu item updated successfully!')
        return redirect('menu_item_list')
    return render(request, 'menu/item_form.html', {'form': form, 'title': 'Edit Menu Item'})

@login_required
@manager_or_admin_required
def menu_item_delete(request, pk):
    item = get_object_or_404(MenuItem, pk=pk)
    if request.method == 'POST':
        item.delete()
        messages.success(request, 'Menu item deleted successfully!')
        return redirect('menu_item_list')
    return render(request, 'menu/item_confirm_delete.html', {'item': item})
