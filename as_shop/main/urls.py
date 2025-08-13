from django.urls import path 
from .views import *

urlpatterns = [
    path('',home,name='home'),
    path('contact/',contact,name='contact'),
    path('products/',products_view,name='products'),
    path('detail/<int:id>/',product_detail,name='detail'),
]
