from django import forms
from .models import Kitob, Muallif, Janr, KitobBahosi


class KitobForm(forms.ModelForm):
    class Meta:
        model = Kitob
        fields = ['nomi', 'muallif', 'janr', 'nashr_yili', 'tavsif', 'rasm']
        widgets = {
            'nomi': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Kitob nomi'}),
            'muallif': forms.Select(attrs={'class': 'form-control'}),
            'janr': forms.Select(attrs={'class': 'form-control'}),
            'nashr_yili': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': '2024'}),
            'tavsif': forms.Textarea(
                attrs={'class': 'form-control', 'rows': 5, 'placeholder': 'Kitob haqida qisqacha...'}),
            'rasm': forms.ClearableFileInput(attrs={'class': 'form-control'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['muallif'].empty_label = "Muallif tanlang"
        self.fields['janr'].empty_label = "Janr tanlang"


class BahoForm(forms.ModelForm):
    class Meta:
        model = KitobBahosi
        fields = ['baho', 'izoh']
        widgets = {
            'baho': forms.NumberInput(attrs={'class': 'form-control', 'min': 1, 'max': 5}),
            'izoh': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Izoh qoldiring...'}),
        }


class MuallifForm(forms.ModelForm):
    class Meta:
        model = Muallif
        fields = ['ism', 'familiya', 'tugilgan_yil', 'tarjimai_hol']
        widgets = {
            'ism': forms.TextInput(attrs={'class': 'form-control'}),
            'familiya': forms.TextInput(attrs={'class': 'form-control'}),
            'tugilgan_yil': forms.NumberInput(attrs={'class': 'form-control'}),
            'tarjimai_hol': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
        }


class JanrForm(forms.ModelForm):
    class Meta:
        model = Janr
        fields = ['nomi']
        widgets = {
            'nomi': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Masalan: Roman, Fantastika...'}),
        }