from django.contrib import admin
from .models import Supplier, Inventory, Purchase

@admin.register(Supplier)
class SupplierAdmin(admin.ModelAdmin):
    list_display = ['name', 'phone', 'email']

@admin.register(Inventory)
class InventoryAdmin(admin.ModelAdmin):
    list_display = ['item_name', 'quantity', 'unit', 'minimum_stock', 'supplier', 'is_low_stock']
    list_filter = ['unit', 'supplier']

@admin.register(Purchase)
class PurchaseAdmin(admin.ModelAdmin):
    list_display = ['supplier', 'inventory_item', 'quantity', 'cost', 'purchase_date']
