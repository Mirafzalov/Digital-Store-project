from django import forms
from .models import Category, Delivery, Customer
from django_svg_image_form_field import SvgAndImageFormField
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.models import User

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        exclude = []
        field_classes = {
            'icon': SvgAndImageFormField,
        }



# Авторизация
class LoginForm(AuthenticationForm):
    username = forms.CharField(label=False, widget=forms.TextInput(attrs={
        'class': 'form-control'
    }))

    password = forms.CharField(label=False, widget=forms.PasswordInput(attrs={
        'class': 'form-control'
    }))



class RegisterForm(UserCreationForm):
    username = forms.CharField(label=False, widget=forms.TextInput(attrs={
        'class': 'form-control'
    }))

    password1 = forms.CharField(label=False, widget=forms.PasswordInput(attrs={
        'class': 'form-control'
    }))

    password2 = forms.CharField(label=False, widget=forms.PasswordInput(attrs={
        'class': 'form-control'
    }))

    email = forms.EmailField(label=False, widget=forms.EmailInput(attrs={
        'class': 'form-control'
    }))

    first_name = forms.CharField(label=False, widget=forms.TextInput(attrs={
        'class': 'form-control'
    }))

    last_name = forms.CharField(label=False, widget=forms.TextInput(attrs={
        'class': 'form-control'
    }))

    class Meta:
        model = User
        fields = ('username', 'password1', 'password2', 'email', 'first_name', 'last_name')






class DeliveryForm(forms.ModelForm):
    class Meta:
        model = Delivery
        fields = ('region', 'city', 'address', 'comment', 'phone', 'first_name', 'last_name', 'email')
        widgets = {
            'region': forms.Select(attrs={'class': 'form-control'}),
            'city': forms.Select(attrs={'class': 'form-control'}),
            'address': forms.TextInput(attrs={'class': 'form-control'}),
            'comment': forms.Textarea(attrs={'class': 'form-control'}),
            'phone': forms.TelInput(attrs={'class': 'form-control'}),
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
        }



class EditAccountForm(forms.ModelForm):
    email = forms.EmailField(label=False, widget=forms.EmailInput(attrs={
        'class': 'form-control'
    }))

    first_name = forms.CharField(label=False, widget=forms.TextInput(attrs={
        'class': 'form-control'
    }))

    last_name = forms.CharField(label=False, widget=forms.TextInput(attrs={
        'class': 'form-control'
    }))

    class Meta:
        model = User
        fields = ('email', 'first_name', 'last_name')


class EditCustomerForm(forms.ModelForm):
    phone = forms.CharField(widget=forms.TelInput(attrs={
        'class': 'form-control'
    }))




    class Meta:
        model = Customer
        fields = ('phone', )

