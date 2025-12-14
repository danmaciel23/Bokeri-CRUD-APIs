from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User
from .models import Livro

class LivroFuncionalidadesTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(username='teste', password='123456')
        self.livro = Livro.objects.create(
            titulo='Livro Teste',
            autor='Autor Teste',
            editora='Editora Teste',
            ano_publicacao=2020,
            resumo='Resumo Teste',
            nota=5,
            usuario=self.user
        )

    def test_login(self):
        response = self.client.post(reverse('login'), {'username': 'teste', 'password': '123456'})
        self.assertEqual(response.status_code, 302)  

    def test_criar_livro(self):
        self.client.login(username='teste', password='123456')
        response = self.client.post(reverse('criar-livros'), {
            'titulo': 'Novo Livro',
            'autor': 'Novo Autor',
            'editora': 'Nova Editora',
            'ano_publicacao': 2021,
            'resumo': 'Novo Resumo',
            'nota': 4,
        })
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Livro.objects.filter(titulo='Novo Livro').exists())

    def test_editar_livro(self):
        self.client.login(username='teste', password='123456')
        response = self.client.post(reverse('editar-livro', args=[self.livro.pk]), {
            'titulo': 'Livro Editado',
            'autor': self.livro.autor,
            'editora': self.livro.editora,
            'ano_publicacao': self.livro.ano_publicacao,
            'resumo': self.livro.resumo,
            'nota': self.livro.nota,
        })
        self.assertEqual(response.status_code, 302)
        self.livro.refresh_from_db()
        self.assertEqual(self.livro.titulo, 'Livro Editado')

    def test_apagar_livro(self):
        self.client.login(username='teste', password='123456')
        response = self.client.post(reverse('deletar-livro', args=[self.livro.pk]))
        self.assertEqual(response.status_code, 302)
        self.assertFalse(Livro.objects.filter(pk=self.livro.pk).exists())
