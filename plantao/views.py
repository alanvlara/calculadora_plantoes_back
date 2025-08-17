from rest_framework.response import Response
from rest_framework import viewsets
from rest_framework.decorators import action

from plantao.models import Plantao
from plantao.serializers import PlantaoSerializer


class PlantaoView(viewsets.ModelViewSet):
    queryset = Plantao.objects.all()
    serializer_class = PlantaoSerializer
    
    @action(detail=False, methods=["get"], url_path="por-periodo")
    def listar_por_periodo(self, request):
        data_inicio = request.query_params.get("inicio")
        data_fim = request.query_params.get("fim")

        queryset = self.get_queryset()
        if data_inicio and data_fim:
            queryset = queryset.filter(data__range=[data_inicio, data_fim])

        serializer = self.get_serializer(queryset, many=True)
        plantoes_data = serializer.data

        # calcular o total a partir dos dados serializados
        total = sum([float(p.get("custo_total", 0)) for p in plantoes_data])

        return Response({
            "plantoes": plantoes_data,
            "total": total
        })