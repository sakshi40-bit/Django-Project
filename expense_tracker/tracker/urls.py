from django.urls import path
from . import views

urlpatterns = [
    
path('', views.home, name='home'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('add/', views.add_expense, name='add_expense'),
    path('view/', views.view_expense, name='view_expense'),
    path('edit/<int:id>/', views.edit_expense, name='edit'),
    path('delete/<int:id>/', views.delete_expense, name='delete'),
    path('monthly/', views.monthly, name='monthly'),
    path('yearly/', views.yearly, name='yearly'),
    path('filter/',views.filter_category, name='filter_category'),
]