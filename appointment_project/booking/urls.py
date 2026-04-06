from django.urls import path
from . import views

from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('services/', views.services, name='services'),
    path('contact/', views.contact, name='contact'),
    path('login/', views.login, name='login'),
    path('success/', views.success, name='success'),
    path('book/', views.book, name='book'),
    path('about/', views.about, name='about'),
    path('', views.home),
    path('register/',views.register, name='register'),
    path('appointments/', views.appointments, name='appointments'),


]