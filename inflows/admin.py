from django.contrib import admin
from .models import inflow


@admin.register(inflow)
class InflowAdmin(admin.ModelAdmin):
    list_display = ('supplier', 'product', 'quantity',)
    search_fields = ('supplier__name', 'product__title',)
