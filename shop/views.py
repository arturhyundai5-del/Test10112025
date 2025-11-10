from django.shortcuts import render, redirect
from .models import *
from .forms import ProductForm
# Create your views here.
from django.contrib import messages

app_name = 'shop'

def all_product(request):
    products = Product.objects.all()
    return render(request, 'all_products.html', {'products': products})

def add_product(request):
    if request.method == "POST":
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('shop:all_products')
    else:
        form = ProductForm()
    return render(request, 'add_product.html', {'form': form})