from django.contrib import admin

# Register your models here.

from .models import Funcionario


@admin.register(Funcionario)
class FuncionarioAdmin(admin.ModelAdmin):
    list_display = ('nome', 'email', 'cargo', 'data_contratacao')
    search_fields = ('nome', 'email', 'cargo')


