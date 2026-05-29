from rest_framework import serializers
from django.utils import timezone
from .models import Profissional
from apps.servicos.serializers import ServicoSerializer
from apps.agendamentos.models import Agendamento

class AgendamentoResumoSerializer(serializers.ModelSerializer):
    servico_nome = serializers.CharField(source='servico.nome', read_only=True)

    class Meta:
        model = Agendamento
        fields = ['data_hora_inicio', 'servico_nome']
        read_only_fields = fields

class ProfissionalDetailSerializer(serializers.ModelSerializer):
    servicos = ServicoSerializer(many=True, read_only=True)
    usuario = serializers.SlugRelatedField(read_only=True, slug_field='username')
    proximos_agendamentos = serializers.SerializerMethodField()

    class Meta:
        model= Profissional
        fields = ['usuario', 'servicos', 'bio', 'ativo', 'duracao_padrao', 'proximos_agendamentos']
        read_only_fields=('servicos', 'proximos_agendamentos')

    def get_proximos_agendamentos(self, obj):
        agendamentos = Agendamento.objects.filter(
            profissional=obj,
            data_hora_inicio__gte=timezone.now(),
            status__in=['pendente', 'confirmado']
        ).order_by('data_hora_inicio')[:3]

        return AgendamentoResumoSerializer(agendamentos, many=True).data
