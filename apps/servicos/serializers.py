from rest_framework import serializers
from .models import Servico

class ServicoSerializer(serializers.ModelSerializer):
    profissionais = serializers.StringRelatedField(
        many=True,
        source='profissional_set'
    )
    duracao_formatada = serializers.SerializerMethodField()

    class Meta:
        model = Servico
        fields = ['nome', 'descricao', 'duracao', 'preco', 'ativo', 'profissionais', 'duracao_formatada']
        read_only_fields = ('profissionais', 'duracao_formatada')

    def validate_preco(self, value):
        if value <= 0:
            raise serializers.ValidationError(
                'O preço deve ser maior que zero'
            )
        return value

    def validate_duracao(self, value):
        if value <= 0:
            raise serializers.ValidationError(
                'A duração do atendimento deve ser maior que zero'
            )
        return value
    
    def get_duracao_formatada(self, obj):
        duracao = obj.duracao
        duracao_formatada = ""

        if duracao >= 60:
            horas = duracao // 60
            minutos = duracao % 60
            duracao_formatada = f"{horas}h {minutos}min"
        else:
            duracao_formatada = f"{duracao}min"

        return duracao_formatada