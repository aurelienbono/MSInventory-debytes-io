from django.urls import path 
from . import views

urlpatterns=[
    path('auth/login/', views.login_customers, name='login_customers'),
    path('auth/register/', views.register_customers, name='register_customers'),
]