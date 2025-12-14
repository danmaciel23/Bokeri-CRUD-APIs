from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView, View 
from .models import Livro
from .forms import LivroForm
from django.http import FileResponse, Http404
from rest_framework.generics import ListAPIView, DestroyAPIView, RetrieveAPIView, CreateAPIView, UpdateAPIView
from rest_framework import permissions
from rest_framework.authentication import TokenAuthentication
from .serializers import LivroSerializer
from livroweb import settings
from django.contrib.auth.mixins import LoginRequiredMixin
import os


class ListarLivros(LoginRequiredMixin, ListView):
    model = Livro
    template_name = 'livro/listar.html'
    context_object_name = 'livros'

    def get_queryset(self):
        return Livro.objects.filter(usuario=self.request.user)
# Create your views here.

class DetalheLivro(LoginRequiredMixin, DetailView):
    model = Livro
    template_name = 'livro/detalhar.html'
    context_object_name = 'livro'

    def form_valid(self, form):
        form.instance.usuario = self.request.user
        return super().form_valid(form)


class CriarLivro(LoginRequiredMixin, CreateView):
    def form_valid(self, form):
        form.instance.usuario = self.request.user
        return super().form_valid(form)
    
    model = Livro
    form_class = LivroForm
    template_name = 'livro/criar.html'
    success_url = reverse_lazy('listar-livros')

    


class AtualizarLivro(LoginRequiredMixin, UpdateView):
    model = Livro
    form_class = LivroForm
    template_name = 'livro/editar.html'
    success_url = reverse_lazy('listar-livros')

    def form_valid(self, form):
        form.instance.usuario = self.request.user
        return super().form_valid(form)

""""
class DeletarLivro(LoginRequiredMixin, DeleteView):
    model = Livro
    template_name = 'livro/deletar.html'
    success_url = reverse_lazy('listar-livros')

    def form_valid(self, form):
        form.instance.usuario = self.request.user
        return super().form_valid(form)
"""


def DeletarLivro(request, pk):
    if request.method == 'POST':
        livro = get_object_or_404(Livro, pk=pk, usuario=request.user)
        livro.delete()
        return redirect('listar-livros')
    return redirect('listar-livros')


class CapaLivro(View):
    def get(self, request, arquivo):
        try:
            livro = Livro.objects.get(capa='livro/fotos/{}' .format(arquivo))

            caminho_arquivo = os.path.join(settings.MEDIA_ROOT, livro.capa.name)

        # Verifica se o arquivo realmente existe
            if not os.path.exists(caminho_arquivo):
                raise Http404("Arquivo não encontrado")

            # Retorna o arquivo como resposta
            return FileResponse(open(caminho_arquivo, 'rb'), content_type='image/jpeg')

        except Livro.DoesNotExist:
            raise Http404("Livro com essa capa não encontrado")
        except Exception as e:
            raise Http404(f"Erro ao acessar o arquivo: {str(e)}")
            
class APIListarLivro(ListAPIView):

    queryset = Livro.objects.all()
    serializer_class = LivroSerializer
    permission_classes = [permissions.IsAuthenticated]
    authentication_classes = [TokenAuthentication]

    def get_queryset(self):
        return Livro.objects.all().order_by('id')
    
class APIDeletarLivro(DestroyAPIView):

    queryset = Livro.objects.all()
    serializer_class = LivroSerializer
    authentication_classes = [TokenAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        """
        Retorna o veículo a ser excluído.
        """
        return Livro.objects.all()
    
class APIDetalheLivro(RetrieveAPIView):

    queryset = Livro.objects.all()
    serializer_class = LivroSerializer
    permission_classes = [permissions.IsAuthenticated]
    authentication_classes = [TokenAuthentication]

    
    
class APICriarLivro(CreateAPIView):

    queryset = Livro.objects.all()
    serializer_class = LivroSerializer
    permission_classes = [permissions.IsAuthenticated]
    authentication_classes = [TokenAuthentication]

    def perform_create(self, serializer):
        serializer.save(usuario=self.request.user)

class APIAtualizarLivro(UpdateAPIView):

    queryset = Livro.objects.all()
    serializer_class = LivroSerializer
    permission_classes = [permissions.IsAuthenticated]
    authentication_classes = [TokenAuthentication]

    def get_object(self):
        return Livro.objects.get(pk=self.kwargs['pk'])

    def perform_update(self, serializer):
        serializer.save(usuario=self.request.user)

