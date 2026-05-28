from django.db.models.signals import pre_save
from django.dispatch import receiver
from .models import Agendamento, HistoricoAgendamento

@receiver(pre_save, sender=Agendamento)
def registrar_historico(sender, instance, **kwargs):
    if not instance.pk:
        return  # criação, não há status anterior
    try:
        anterior = Agendamento.objects.get(pk=instance.pk)
    except Agendamento.DoesNotExist:
        return
    if anterior.status != instance.status:
        HistoricoAgendamento.objects.create(
            agendamento=instance,
            status_anterior=anterior.status,
            status_novo=instance.status,
        )