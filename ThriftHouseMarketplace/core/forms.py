from django import forms
from .models import Product

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        #exclude fields that should be set automatically 
        exclude = ('seller', 'is_sold')
