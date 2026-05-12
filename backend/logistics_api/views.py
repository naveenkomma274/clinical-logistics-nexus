from rest_framework import viewsets
from .models import Shipment
from .serializers import ShipmentSerializer

class ShipmentViewSet(viewsets.ModelViewSet):
    queryset = Shipment.objects.all().order_by('-last_updated')
    serializer_class = ShipmentSerializer

    def perform_create(self, serializer):
        """
        Custom logic to simulate AI risk assessment during creation.
        If temp is outside the 2-8°C range, mark as 'At Risk'.
        """
        temp = serializer.validated_data.get('current_temp')
        is_risk = False
        if temp < 2.0 or temp > 8.0:
            is_risk = True
        
        serializer.save(is_at_risk=is_risk)