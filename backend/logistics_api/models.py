from django.db import models
import uuid

class Shipment(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    shipment_id = models.CharField(max_length=50, unique=True)
    medication_name = models.CharField(max_length=255)
    
    # Cold Chain Monitoring
    current_temp = models.DecimalField(max_digits=5, decimal_places=2)
    is_at_risk = models.BooleanField(default=False)
    
    # Audit timestamps for GxP
    created_at = models.DateTimeField(auto_now_add=True)
    last_updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.shipment_id} - {self.medication_name}"