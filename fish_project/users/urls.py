# users/urls.py

from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    # Registration
    path('register/fisherman/', views.register_fisherman, name='register_fisherman'),
    path('register/merchant/', views.register_merchant, name='register_merchant'),
    path('register/customer/', views.register_customer, name='register_customer'),

    # Login / Logout
    path('login/', auth_views.LoginView.as_view(template_name='users/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='homepage'), name='logout'),

    # Dashboards
    path('dashboard/fisherman/', views.fisherman_dashboard, name='fisherman_dashboard'),
    path('dashboard/merchant/', views.merchant_dashboard, name='merchant_dashboard'),
    path('dashboard/customer/', views.customer_dashboard, name='customer_dashboard'),
    path('auction/delete/<int:pk>/', views.delete_auction, name='delete_auction'),
]