from rest_framework import serializers

from .models import Plantao

class PlantaoSerializer(serializers.ModelSerializer):
    def create(self, validated_data):
        return super().create(validated_data)

    class Meta:
        model = Plantao
        fields = [
            'id', 'data', 'hora_inicio', 'hora_fim', 'nome_medico',
            'horas_item_1', 'horas_item_2',
            'horas_item_3', 'horas_item_4',
            'custo_total'
        ]
