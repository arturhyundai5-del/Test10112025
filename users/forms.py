from django import forms
from .models import *
from django.core.exceptions import ValidationError

class SignUpForm(forms.ModelForm):
    password1 = forms.CharField(required=True, label='Пароль', widget=forms.PasswordInput)
    password2 = forms.CharField(required=True, label='Повторите пароль', widget=forms.PasswordInput)
    class Meta:
        model = CustomUser
        fields = ('username', 'first_name', 'last_name', 'email', 'user_image', 'phone_number', 'password1', 'password2', 'role')

    def clean(self):
        cleaned = super().clean()
        password1 = self.cleaned_data.get('password1')
        password2 = self.cleaned_data.get('password2')
        if password1 != password2:
            return ValidationError("Пароли не совпадают")
        return cleaned
    
    def save(self, commit=True):
        user = super().save(commit=False)
        password = self.cleaned_data.get("password1")
        if password:
            user.set_password(password)
        if commit:
            user.save()
            if user.role == "seller":
                Seller.objects.create(user=user)
        return user
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            field.widget.attrs['class'] = name


class SignInForm(forms.ModelForm):
    username = forms.CharField(label='Имя пользователя')
    password1 = forms.CharField(required=True, label='Пароль', widget=forms.PasswordInput)
    class Meta:
        model = CustomUser
        fields = ('username','password1')


        