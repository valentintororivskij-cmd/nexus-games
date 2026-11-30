
from django import forms
from .models import ShippingAddress


class ShippingAddressForm(forms.ModelForm):
    class Meta:
        model = ShippingAddress
        fields = [
            "full_name",
            "phone_number",
            "city",
            "street",
            "house",
            "apartment",
            "postal_code",
        ]

        labels = {
            "full_name": "ПІБ",
            "phone_number": "Номер телефону",
            "city": "Місто",
            "street": "Вулиця",
            "house": "Будинок",
            "apartment": "Квартира",
            "postal_code": "Поштовий індекс",
        }

        widgets = {
            "full_name": forms.TextInput(attrs={"placeholder": "Ваше ім'я та прізвище"}),
            "phone_number": forms.TextInput(attrs={"placeholder": "+380..."}),
            "city": forms.TextInput(attrs={"placeholder": "Місто"}),
            "street": forms.TextInput(attrs={"placeholder": "Вулиця"}),
            "house": forms.TextInput(attrs={"placeholder": "Номер будинку"}),
            "apartment": forms.TextInput(attrs={"placeholder": "Номер квартири"}),
            "postal_code": forms.TextInput(attrs={"placeholder": "Поштовий індекс"}),
        }
