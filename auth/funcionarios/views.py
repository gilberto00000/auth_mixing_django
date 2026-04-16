from django.shortcuts import render
from django.views.generic import TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import DetailView
from .models import Funcionario

# Create your views here.

class PainelView(LoginRequiredMixin, TemplateView):
    template_name = 'painel.html'

class PerfilView(LoginRequiredMixin, DetailView):
    model = Funcionario
    template_name = 'perfil.html'
    context_object_name = 'funcionario'

    def get_object(self):
        return Funcionario.objects.get(user=self.request.user)
    

class HomePublicaView(TemplateView):
    template_name = 'home.html'