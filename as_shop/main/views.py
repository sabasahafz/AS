from django.shortcuts import render
from .models import *


def home(request):
    print(request.user)
    adjective_products = Products.objects.filter(adjective = True)
    categories = Categories.objects.all()
    return render(request,'main/home.html',{"adjective_products" : adjective_products,"categories" : categories})


def contact(request):
    return render(request,'main/contact.html')


def products_view(request):
    products = Products.objects.all().order_by('-id')
    categories = Categories.objects.all()
    return render(request,'shop/products.html',{"products" : products,"categories" : categories})


def product_detail(request,id):
    product = Products.objects.get(id = id)
    return render(request,'shop/detail.html',{"product" : product})