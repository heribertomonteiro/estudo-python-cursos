from rest_framework import serializers
from .models import Curso, Avaliacao

class AvaliacaoSerializer(serializers.ModelSerializer):

    class Meta:
        extra_kwargs = {
            'email': {'write_only': True}
        }

        model = Avaliacao
        fields = ['id', 'curso', 'nome', 'email', 'comentario', 'nota', 'criado_em', 'atualizado_em', 'ativo']

class CursoSerializer(serializers.ModelSerializer):

    class Meta:
        model = Curso
        fields = ['id', 'nome', 'url', 'criado_em', 'atualizado_em', 'ativo']