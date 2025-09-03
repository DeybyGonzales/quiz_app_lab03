from django import forms
from .models import Category

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name', 'description', 'icon', 'exams']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'input'}),
            'description': forms.Textarea(attrs={'class': 'textarea', 'rows': 3}),
            'icon': forms.TextInput(attrs={'class': 'input', 'placeholder': 'Ej: 💻 o 🗄️'}),
            'exams': forms.CheckboxSelectMultiple(),  # seleccionar exámenes existentes
        }
