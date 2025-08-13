from django.shortcuts import render
from django.http import JsonResponse
import random
from django.contrib.auth import login,authenticate
from django.shortcuts import redirect
from .models import *
from .forms import *
from .kavehnegar.utils import *


def send_otp(request):
    phone = request.POST.get("phone_number")
    code = str(random.randint(1000, 9999))
    OTP.objects.create(phone_number=phone, code=code)
    print(send_sms(0,0))
    # اینجا باید API ارسال پیامک رو صدا بزنی
    # مثلا: kavenegar_api.send(code, phone)

    return JsonResponse({"status": "ok", "message": "کد ارسال شد"})


def verify_otp(request):
    phone = request.POST.get("phone_number")
    code = request.POST.get("code")
    otp_obj = OTP.objects.filter(phone_number=phone, code=code).last()

    if otp_obj and otp_obj.is_valid():
        user, created = User.objects.get_or_create(phone_number=phone)
        login(request, user)
        return redirect("home")
    else:
        return JsonResponse({"status": "error", "message": "کد نامعتبر است"})
    

def user_register(request):
    """مرحله ۱: گرفتن شماره موبایل و ارسال کد"""
    if request.method == "POST":
        form = PhoneForm(request.POST)
        if form.is_valid():
            print("form")
            phone = form.cleaned_data["phone_number"]

            # تولید کد و ذخیره
            code = str(random.randint(1000, 9999))
            
            otp_obj, created = OTP.objects.update_or_create(phone_number=phone, code=code)

            # ارسال پیامک
            print(send_sms(phone, code))

            # هدایت به مرحله تایید
            return redirect(f"/auth/verify_otp/{phone}")
    else:
        form = PhoneForm()

    return render(request, "authentication/register.html", {"form": form})


def verify_otp(request, phone):
    if request.method == "POST":
        form = OTPForm(request.POST)
        if form.is_valid():
            code = form.cleaned_data["code"]
            otp_obj = OTP.objects.filter(phone_number=phone, code=code).last()
            if otp_obj and otp_obj.is_valid():
                user = authenticate(request, phone_number=phone)
                if user is not None and user.is_active:
                    login(request, user)
                    return redirect("home")
                else:
                    form.add_error("code", "کاربر معتبر نیست")
            else:
                form.add_error("code", "کد نامعتبر یا منقضی است")
    else:
        form = OTPForm()

    return render(request, "authentication/verify_otp.html", {"form": form})


def account(request):
    # shopping_cart_form = 
    # user_addresses = 
    orders = []
    # if request.method == "POST":
    #     form = OTPForm(request.POST)
    #     if form.is_valid():
    #         code = form.cleaned_data["code"]
    #         otp_obj = OTP.objects.filter(phone_number=phone, code=code).last()
    #         if otp_obj and otp_obj.is_valid():
    #             user = authenticate(request, phone_number=phone)
    #             if user is not None and user.is_active:
    #                 login(request, user)
    #                 return redirect("home")
    #             else:
    #                 form.add_error("code", "کاربر معتبر نیست")
    #         else:
    #             form.add_error("code", "کد نامعتبر یا منقضی است")
    # else:
    #     form = OTPForm()

    return render(request, "authentication/account.html")