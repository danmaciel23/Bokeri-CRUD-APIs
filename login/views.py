from django.views.generic import View
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.conf import settings
from rest_framework.authtoken.views import ObtainAuthToken
from rest_framework.response import Response
from rest_framework.authtoken.models import Token
from django.contrib.auth.forms import AuthenticationForm
from .forms import *
from django.contrib.auth.models import User
from django.contrib import messages


class login_view(View):

    def get(self, request):
        Contexto = {'mensagem': ''}
        if request.user.is_authenticated:
            return redirect("/livros")
        else:
            return render(request, 'login.html', Contexto)
    #obtem os valores nos campos de user e senha no form login.html   
    def post(self, request):
        username = request.POST.get('username', None)
        password = request.POST.get('password', None)

        user = authenticate(request, username = username, password = password)
        if user is not None:
            #verifica se o usuario nao esta off no sistema
            if user.is_active:
                login(request, user)
                return redirect("/livros/") 
            
            return render( request, 'login.html',  {'mensagem': 'Usuário inativo'})
        
        return render( request, 'login.html',  {'mensagem': 'Usuário ou senha inválidos'})

        
"""
def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')  # ou para onde quiser
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})



"""
def logout_view(request):
    logout(request)
    return redirect('login') 

def register_view(request):
    if request.method == 'POST':
        form = SubiscribeForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['user']
            password = form.cleaned_data['password']
            confirm_password = form.cleaned_data['confirm_password']
            
            if User.objects.filter(username=username).exists():
                messages.error(request, 'Usuário já existe! Escolha outro nome.')
            elif password != confirm_password:
                messages.error(request, 'As senhas não coincidem.')
            else:
                User.objects.create_user(username=username, password=password)
                messages.success(request, 'Usuário criado com sucesso! Faça login.')
                return redirect('login')
    else:
        form = SubiscribeForm()
    return render(request, 'register.html', {'form': form})


class LoginAPI(ObtainAuthToken):

    def post(self, request, *args, **kwargs):
        serializer = self.serializer_class(
            data=request.data,
            context={
                'request': request
            }
        )
        serializer.is_valid(raise_exception=True)
        user = serializer.validated_data['user']
        token, created = Token.objects.get_or_create(user=user)
        return Response({
            'id': user.id,
            'nome': user.first_name,
            'email': user.email,
            'token': token.key
        })
    