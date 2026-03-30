from django.db import models

class Base(models.Model):
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)
    ativo = models.BooleanField(default=True)

    class Meta:
        abstract = True

class Curso(Base):
    nome = models.CharField(max_length=255)
    url = models.URLField(unique=True)

    class Meta:
        verbose_name = 'Curso'
        verbose_name_plural = 'Cursos'
        ordering = ['id']

    def __str__(self):
        return self.nome
    
class Avaliacao(Base):
    curso = models.ForeignKey(Curso, on_delete=models.CASCADE, related_name='avaliacoes')
    nome = models.CharField(max_length=255)
    email = models.EmailField()
    comentario = models.TextField()
    nota = models.DecimalField(max_digits=3, decimal_places=1)

    class Meta:
        verbose_name = 'Avaliação'
        verbose_name_plural = 'Avaliações'
        unique_together = ['curso', 'email']
        ordering = ['id']

    def __str__(self):
        return f'{self.nome} avaliou com a nota - {self.nota}'
