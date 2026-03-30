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

    #1 Nested Relationship
    avaliacoes = AvaliacaoSerializer(many=True, read_only=True)

    #2 Hyperlinked Related Field
    #avaliacoes = serializers.HyperlinkedRelatedField(many=True, read_only=True, view_name='avaliacao-detail', lookup_url_kwarg='avaliacao_pk')

    #3 Primary Key Related Field
    #avaliacoes = serializers.PrimaryKeyRelatedField(many=True, read_only=True)

    class Meta:
        model = Curso
        fields = ['id', 'nome', 'url', 'criado_em', 'atualizado_em', 'ativo', 'avaliacoes']