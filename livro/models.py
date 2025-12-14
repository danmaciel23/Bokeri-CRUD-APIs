from django.db import models
from django.contrib.auth.models import User

class Livro(models.Model):
    titulo = models.CharField(max_length=100)
    autor = models.CharField(max_length=100)
    editora = models.CharField(max_length=100)
    ano_publicacao = models.IntegerField()
    capa = models.ImageField(upload_to='livro/fotos/', null=True, blank=True)
    resumo = models.TextField()
    nota = models.IntegerField(choices=[(i, str(i)) for i in range(1, 6)])
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    
    def __str__(self):
        return self.titulo


