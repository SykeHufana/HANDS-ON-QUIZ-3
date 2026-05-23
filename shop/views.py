# shop/views.py
from django.shortcuts import render
from .models import Product

def product_list(request):
    # Fetch all product records from the DB
    products = Product.objects.all()
    
    # Send them over to the HTML template
    return render(request, 'product_list.html', {'products': products})