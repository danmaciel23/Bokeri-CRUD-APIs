from django.urls import path
from .views import *

urlpatterns = [

    path('', ListarLivros.as_view(), name='listar-livros'),
    path('livros/<int:pk>/', DetalheLivro.as_view(), name='detalhar-livro'),
    path('livros/create/', CriarLivro.as_view(), name='criar-livros'),
    path('livros/<int:pk>/update/', AtualizarLivro.as_view(), name='editar-livro'),
    path('livros/<int:pk>/delete/', DeletarLivro, name='deletar-livro'),
    path('livros/capa/<str:arquivo>/', CapaLivro.as_view(), name='livro-capa'),
    path('api/', APIListarLivro.as_view(), name='api-listar-livros'),
    path('detalhar-api/<int:pk>/', APIDetalheLivro.as_view(), name='api-detalhe-livro'),
    path('api/create/', APICriarLivro.as_view(), name='api-criar-livro'),
    path('editar-api/<int:pk>/update/', APIAtualizarLivro.as_view(), name='api-atualizar-livro'),
    path('api/<int:pk>/', APIDeletarLivro.as_view(), name='api-deletar-livro'),

]