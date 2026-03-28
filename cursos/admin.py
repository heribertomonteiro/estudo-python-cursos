from django.contrib import admin
from .models import Curso, Avaliacao

@admin.register(Curso)
class CursoAdmin(admin.ModelAdmin):
    list_display = ['id', 'nome', 'url', 'criado_em', 'atualizado_em', 'ativo']
    search_fields = ['nome']
    list_filter = ['criado_em', 'atualizado_em', 'ativo']

@admin.register(Avaliacao)
class AvaliacaoAdmin(admin.ModelAdmin):
    list_display = ['id', 'curso', 'nome', 'email', 'nota', 'criado_em', 'atualizado_em', 'ativo']
    search_fields = ['nome', 'email']
    list_filter = ['criado_em', 'atualizado_em', 'ativo']
