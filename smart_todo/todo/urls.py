from django.contrib import admin
from django.urls import path
from . import views   # ✅ ye add karo

from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard),
    path('add/', views.add_task),
    path('tasks/', views.task_list),

    path('login/', views.login_view), 
    path('register/', views.register_view),  # ✅ ye add karo
]