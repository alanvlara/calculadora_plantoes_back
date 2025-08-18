from datetime import datetime, time, timedelta
from django.db import models
from decimal import Decimal, ROUND_HALF_UP


class Plantao(models.Model):
    data = models.DateField()
    hora_inicio = models.TimeField()
    hora_fim = models.TimeField()
    nome_medico = models.CharField(default='Liamara Correa', max_length=100)
    
    # Horas calculadas
    horas_item_1 = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    horas_item_2 = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    horas_item_3 = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    horas_item_4 = models.DecimalField(max_digits=5, decimal_places=2, default=0)

    # Total em R$
    custo_total = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    
    def calcular_horas_e_custos(self):
        """Calcula horas e custo total do plantão"""

        inicio = datetime.combine(self.data, self.hora_inicio)
        fim = datetime.combine(self.data, self.hora_fim)
        if fim <= inicio:
            fim += timedelta(days=1)

        dia_ini = datetime.combine(self.data, time(7, 0))
        dia_fim = datetime.combine(self.data, time(19, 0))

        noite1_ini = datetime.combine(self.data, time(19, 0))
        noite1_fim = datetime.combine(self.data, time(23, 59, 59))
        noite2_ini = datetime.combine(self.data + timedelta(days=1), time(0, 0))
        noite2_fim = datetime.combine(self.data + timedelta(days=1), time(7, 0))

        def overlap(i1, f1, i2, f2):
            ini = max(i1, i2)
            fim_ = min(f1, f2)
            horas = max(0, (fim_ - ini).total_seconds() / 3600)
            return Decimal(horas).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

        horas_dia = overlap(inicio, fim, dia_ini, dia_fim)
        horas_noite = (
            overlap(inicio, fim, noite1_ini, noite1_fim) +
            overlap(inicio, fim, noite2_ini, noite2_fim)
        )

        eh_fds = self.data.weekday() >= 5  # 5 = sábado, 6 = domingo

        if eh_fds:
            self.horas_item_3 = horas_dia
            self.horas_item_4 = horas_noite
            self.horas_item_1 = 0
            self.horas_item_2 = 0
        else:
            self.horas_item_1 = horas_dia
            self.horas_item_2 = horas_noite
            self.horas_item_3 = 0
            self.horas_item_4 = 0

        VALOR_ITEM_1 = Decimal("130.00")
        VALOR_ITEM_2 = Decimal("143.00")
        VALOR_ITEM_3 = Decimal("150.00")
        VALOR_ITEM_4 = Decimal("164.00")

        # custo total
        self.custo_total = (
            self.horas_item_1 * VALOR_ITEM_1 +
            self.horas_item_2 * VALOR_ITEM_2 +
            self.horas_item_3 * VALOR_ITEM_3 +
            self.horas_item_4 * VALOR_ITEM_4
        )

    def save(self, *args, **kwargs):
        self.calcular_horas_e_custos()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Plantão do/a {self.nome_medico} em {self.data.strftime('%d/%m/%Y')} - {self.hora_inicio} às {self.hora_fim} - valor {self.custo_total}"