from django import forms
from .models import Product
from PIL import Image
import string
from django.core.exceptions import ValidationError
import os

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ('title', 'category', 'description', 'image', 'stock_units', 'price')
        exclude = ('seller',)

    # def clean(self):
    #     cleaned = super().clean()
    #     seller = pass

    def clean_title(self):
        spec = string.punctiation
        title = self.cleaned_data.get('title')
        if spec in title:
            return ValidationError('Название не должно содержать спец символы')
        return title
    
    def clean_image(self):
        image = self.cleaned_data.get('image')
        if image and image.size > 5 * 1024 * 1024:
            return ValidationError('Размер картинки слишком большой')
        return image
    
    def clean_price(self):
        price = self.changed_data.get('price')
        if price and price < 100:
            return ValidationError('Слишком маленькая цена')
        return price