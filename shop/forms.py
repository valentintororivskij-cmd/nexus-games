
from django import forms
from .models import Review


class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ["rating", "comment"]
        labels = {
            "rating": "Оцінка (від 1 до 5)",
            "comment": "Твій відгук",
        }
        widgets = {
            "rating": forms.NumberInput(attrs={
                "min": 1,
                "max": 5,
            }),
            "comment": forms.Textarea(attrs={
                "rows": 4,
                "placeholder": "Напиши свою думку про гру..."
            }),
        }
