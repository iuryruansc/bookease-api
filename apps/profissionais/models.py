from django.db import models
from django.conf import settings

class Profissional(models.Model):
    usuario  = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='perfil_profissional',
    )
    servicos = models.ManyToManyField('servicos.Servico', blank=True)
    bio      = models.TextField(blank=True)
    ativo    = models.BooleanField(default=True)
    duracao_padrao = models.PositiveIntegerField(help_text='Duração em minutos')

    def __str__(self):
        return str(self.usuario)


class DisponibilidadeSemanal(models.Model):
    DIAS = [
        (0, 'Segunda'), (1, 'Terça'), (2, 'Quarta'),
        (3, 'Quinta'),  (4, 'Sexta'), (5, 'Sábado'), (6, 'Domingo'),
    ]

    profissional = models.ForeignKey(
        Profissional,
        on_delete=models.CASCADE,
        related_name='disponibilidades',
    )
    dia_semana  = models.PositiveSmallIntegerField(choices=DIAS)
    hora_inicio = models.TimeField()
    hora_fim    = models.TimeField()

    class Meta:
        unique_together = ('profissional', 'dia_semana')
        ordering = ['dia_semana', 'hora_inicio']

    def __str__(self):
        return f'{self.profissional} — {self.get_dia_semana_display()} {self.hora_inicio}–{self.hora_fim}'