from django.contrib import admin
from .models import Shipment

@admin.register(Shipment)
class ShipmentAdmin(admin.ModelAdmin):
    # This makes the list view much more professional
    list_display = ('shipment_id', 'medication_name', 'current_temp', 'is_at_risk', 'last_updated')
    list_filter = ('is_at_risk',)
    search_fields = ('shipment_id', 'medication_name')