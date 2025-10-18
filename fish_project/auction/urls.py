# auction/urls.py

from django.urls import path
from . import views

urlpatterns = [
    path('', views.homepage_view, name='homepage'),
    path('auction/<int:pk>/', views.auction_detail_view, name='auction_detail'),
]