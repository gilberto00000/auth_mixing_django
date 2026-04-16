from django.db import models
from django.contrib.auth.models import User

# Create your models here.


class Funcionario(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    nome = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    cargo = models.CharField(max_length=50)
    data_contratacao = models.DateField()

    def __str__(self):
        return self.nome
    

