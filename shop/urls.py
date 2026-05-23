# shop/urls.py
from django.urls import path
from . import views

# Siguraduhing walang typo sa pangalan nito, dapat "urlpatterns" lahat lowercase
urlpatterns = [
    path('products/', views.product_list, name='product_list'),
]