from django.urls import path
from .views import PainelView, PerfilView, HomePublicaView

urlpatterns = [
    path('', HomePublicaView.as_view(), name='home'),
    path('painel/', PainelView.as_view(), name='painel'),
    path('perfil/', PerfilView.as_view(), name='perfil'),
]