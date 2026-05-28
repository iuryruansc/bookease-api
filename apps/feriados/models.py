from django.db import models

class Feriado(models.Model):
    profissional = models.ForeignKey(
        'profissionais.Profissional',
        on_delete=models.CASCADE,
        related_name='feriados',
    )
    data      = models.DateField()
    descricao = models.CharField(max_length=255, blank=True)

    class Meta:
        ordering = ['data']
        unique_together = ('profissional', 'data')

    def __str__(self):
        return f'{self.data} — {self.descricao or "Feriado"}'