from django.db import models
from django.conf import settings

class Agendamento(models.Model):
    class Status(models.TextChoices):
        PENDENTE   = 'pendente',   'Pendente'
        CONFIRMADO = 'confirmado', 'Confirmado'
        CANCELADO  = 'cancelado',  'Cancelado'
        CONCLUIDO  = 'concluido',  'Concluído'

    cliente          = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name='agendamentos',
    )
    profissional     = models.ForeignKey(
        'profissionais.Profissional',
        on_delete=models.PROTECT,
        related_name='agendamentos',
    )
    servico          = models.ForeignKey(
        'servicos.Servico',
        on_delete=models.PROTECT,
        related_name='agendamentos',
    )
    data_hora_inicio = models.DateTimeField()
    data_hora_fim    = models.DateTimeField()
    status           = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDENTE,
    )
    observacoes      = models.TextField(blank=True)
    criado_em        = models.DateTimeField(auto_now_add=True)
    atualizado_em    = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-data_hora_inicio']

    def save(self, *args, **kwargs):
        if not self.data_hora_fim and self.servico_id:
            from datetime import timedelta
            minutos = self.profissional.duracao_padrao or self.servico.duracao
            self.data_hora_fim = self.data_hora_inicio + timedelta(minutes=minutos)
        super().save(*args, **kwargs)

    def __str__(self):
        return f'{self.cliente} → {self.profissional} em {self.data_hora_inicio:%d/%m/%Y %H:%M}'


class HistoricoAgendamento(models.Model):
    agendamento    = models.ForeignKey(
        Agendamento,
        on_delete=models.CASCADE,
        related_name='historico',
    )
    status_anterior = models.CharField(max_length=20, choices=Agendamento.Status.choices)
    status_novo     = models.CharField(max_length=20, choices=Agendamento.Status.choices)
    criado_em       = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-criado_em']
        verbose_name_plural = 'Histórico de Agendamentos'

    def __str__(self):
        return f'{self.agendamento}: {self.status_anterior} → {self.status_novo}'