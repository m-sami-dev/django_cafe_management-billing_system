from django.contrib import admin
from .models import Employee

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ['employee_id', 'name', 'position', 'phone', 'salary', 'joining_date', 'is_active']
    list_filter = ['position', 'is_active']
    search_fields = ['name', 'employee_id', 'phone']
