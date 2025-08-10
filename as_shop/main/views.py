from django.shortcuts import render
from .models import *


def home(request):
    adjective_products = Products.objects.filter(adjective = True)
    categories = Categories.objects.all()
    return render(request,'main/home.html',{"adjective_products" : adjective_products,"categories" : categories})
