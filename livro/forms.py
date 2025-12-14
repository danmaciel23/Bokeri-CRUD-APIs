from django import forms
from .models import Livro

class LivroForm(forms.ModelForm):
    class Meta:
        model = Livro
        fields = ['titulo', 'autor', 'resumo', 'capa', 'ano_publicacao', 'editora', 'nota']
        widgets = {
            'titulo': forms.TextInput(attrs={'class': 'form-control'}),
            'autor': forms.TextInput(attrs={'class': 'form-control'}),
            'resumo': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'nota': forms.Select(attrs={'class': 'form-control'}),
            'ano de publicacao': forms.NumberInput(attrs={'class': 'form-control'}),
            'editora': forms.TextInput(attrs={'class': 'form-control'}),
        }
        labels = {
            'titulo': 'Título',
            'autor': 'Autor',
            'resumo': 'Resumo',
            'capa': 'Capa do Livro',
            'nota': 'Nota (1 a 5)',
            'ano de publicacao': 'Ano de Publicação',
            'editora': 'Editora',
        }