from django.contrib import admin
from .models import AirportNode

@admin.register(AirportNode)
class AirportNodeAdmin(admin.ModelAdmin):
    list_display = ('code', 'name', 'duration',)