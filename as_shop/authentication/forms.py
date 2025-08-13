from django import forms

class PhoneForm(forms.Form):
    phone_number = forms.CharField(
        max_length=11,
        label="شماره موبایل خود را وارد کنید.",
        widget=forms.TextInput(attrs={"placeholder": "مثلاً 09123456789"})
    )

    def clean_phone_number(self):
        phone = self.cleaned_data["phone_number"]
        if not phone.isdigit() or not phone.startswith("09") or len(phone) != 11:
            raise forms.ValidationError("شماره موبایل معتبر وارد کنید")
        return phone


class OTPForm(forms.Form):
    code = forms.CharField(
        max_length=6,
        label="کد تایید",
        widget=forms.TextInput(attrs={"placeholder": "کد ارسال شده"})
    )
