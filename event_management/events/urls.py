from django.urls import path
from . import views

# ✅ correct import
from django.contrib.auth.views import LoginView, LogoutView

urlpatterns = [
    path('', views.home, name='home'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('create/', views.create_event, name='create_event'),
    path('update/<int:id>/', views.update_event, name='update_event'),
    path('delete/<int:id>/', views.delete_event, name='delete_event'),
    path('register/', views.register, name='register'),
    path('update/<int:id>/', views.update_event, name='update_event'),
    path('delete/<int:id>/', views.delete_event, name='delete_event'), 
    path('login/', LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', LogoutView.as_view(next_page='/'), name='logout'),
]