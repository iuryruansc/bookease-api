from rest_framework import serializers
from django.utils import timezone
from .models import Agendamento

class AgendamentoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Agendamento
        fields = ('id', 'profissional', 'servico', 'data_hora_inicio',
                  'data_hora_fim', 'status', 'observacoes', 'criado_em')
        read_only_fields = ('data_hora_fim', 'status', 'criado_em')

    def validate_data_hora_inicio(self, value):
        if value < timezone.now():
            raise serializers.ValidationError(
                'Não é possível agendar para uma data/hora no passado.'
            )
        return value

    def validate(self, attrs):
        profissional    = attrs['profissional']
        servico         = attrs['servico']
        inicio          = attrs['data_hora_inicio']

        from datetime import timedelta
        fim = inicio + timedelta(minutes=servico.duracao)

        # Verifica conflito de horário com agendamentos existentes
        conflito = Agendamento.objects.filter(
            profissional=profissional,
            status__in=['pendente', 'confirmado'],
            data_hora_inicio__lt=fim,
            data_hora_fim__gt=inicio,
        )
        if self.instance:
            conflito = conflito.exclude(pk=self.instance.pk)

        if conflito.exists():
            raise serializers.ValidationError(
                'O profissional já possui agendamento neste horário.'
            )

        # Verifica se o profissional atende o serviço solicitado
        if not profissional.servicos.filter(pk=servico.pk).exists():
            raise serializers.ValidationError(
                'Este profissional não realiza o serviço selecionado.'
            )

        return attrs

    def create(self, validated_data):
        # Injeta o cliente como o usuário autenticado
        validated_data['cliente'] = self.context['request'].user
        return super().create(validated_data)