from functools import wraps
from django.shortcuts import redirect
from django.contrib import messages

def admin_required(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if request.user.is_superuser or request.user.groups.filter(name='Admin').exists():
            return view_func(request, *args, **kwargs)
        messages.error(request, 'Access denied. Admin privileges required.')
        return redirect('dashboard')
    return wrapper

def manager_or_admin_required(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if (request.user.is_superuser or 
            request.user.groups.filter(name__in=['Admin', 'Manager']).exists()):
            return view_func(request, *args, **kwargs)
        messages.error(request, 'Access denied. Manager or Admin privileges required.')
        return redirect('dashboard')
    return wrapper

def cashier_or_above(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if (request.user.is_superuser or 
            request.user.groups.filter(name__in=['Admin', 'Manager', 'Cashier']).exists()):
            return view_func(request, *args, **kwargs)
        messages.error(request, 'Access denied.')
        return redirect('dashboard')
    return wrapper
