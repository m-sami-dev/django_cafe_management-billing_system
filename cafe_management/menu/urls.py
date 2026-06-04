from django.urls import path
from . import views

urlpatterns = [
    path('categories/', views.category_list, name='category_list'),
    path('categories/add/', views.category_create, name='category_create'),
    path('categories/<int:pk>/edit/', views.category_update, name='category_update'),
    path('categories/<int:pk>/delete/', views.category_delete, name='category_delete'),
    path('items/', views.menu_item_list, name='menu_item_list'),
    path('items/add/', views.menu_item_create, name='menu_item_create'),
    path('items/<int:pk>/edit/', views.menu_item_update, name='menu_item_update'),
    path('items/<int:pk>/delete/', views.menu_item_delete, name='menu_item_delete'),
]
