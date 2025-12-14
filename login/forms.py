from django import forms

class SubiscribeForm(forms.Form):
    user = forms.CharField(
        label='Usuário',
        max_length=100,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Digite seu nome de usuário'
        })
    )
    password = forms.CharField(
        label='Senha',
        max_length=50,
        widget=forms.PasswordInput(attrs={ 
            'class': 'form-control',
            'placeholder': 'Digite sua senha'
        })
    )
    confirm_password = forms.CharField(
        label='Confirmar',
        max_length=50,
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Confirme sua senha'
        })
    )
