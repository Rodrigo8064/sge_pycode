from django.contrib import admin
from .models import Outflow


@admin.register(Outflow)
class OuflowAdmin(admin.ModelAdmin):
    list_display = ('product', 'quantity', 'created_at', 'update_at',)
    search_fields = ('product__title',)
