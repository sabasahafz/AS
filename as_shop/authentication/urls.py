from django.urls import path 
from .views import *

urlpatterns = [
    path('register/',user_register,name='register'),
    path('verify_otp/<str:phone>/',verify_otp,name='verify_otp'),
    path('account/',account,name='account'),
]