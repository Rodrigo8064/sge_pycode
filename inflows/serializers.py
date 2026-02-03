from rest_framework import serializers
from .models import inflow


class InflowSerializer(serializers.ModelSerializer):

    class Meta:
        model = inflow
        fields = '__all__'
