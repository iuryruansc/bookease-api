from django.db import models

class Servico(models.Model):
    nome      = models.CharField(max_length=100)
    descricao = models.TextField(blank=True)
    duracao   = models.PositiveIntegerField(help_text='Duração em minutos')
    preco     = models.DecimalField(max_digits=8, decimal_places=2)
    ativo     = models.BooleanField(default=True)

    class Meta:
        ordering = ['nome']

    def __str__(self):
        return f'{self.nome} ({self.duracao} min)'