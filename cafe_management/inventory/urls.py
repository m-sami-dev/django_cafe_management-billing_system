from django.urls import path
from . import views

urlpatterns = [
    path('suppliers/', views.supplier_list, name='supplier_list'),
    path('suppliers/add/', views.supplier_create, name='supplier_create'),
    path('suppliers/<int:pk>/edit/', views.supplier_update, name='supplier_update'),
    path('suppliers/<int:pk>/delete/', views.supplier_delete, name='supplier_delete'),
    path('', views.inventory_list, name='inventory_list'),
    path('add/', views.inventory_create, name='inventory_create'),
    path('<int:pk>/edit/', views.inventory_update, name='inventory_update'),
    path('<int:pk>/delete/', views.inventory_delete, name='inventory_delete'),
    path('purchases/', views.purchase_list, name='purchase_list'),
    path('purchases/add/', views.purchase_create, name='purchase_create'),
    path('purchases/<int:pk>/delete/', views.purchase_delete, name='purchase_delete'),
]
