from rest_framework import serializers
from .models import EquipmentHistory

class EquipmentHistorySerializer(serializers.ModelSerializer):
    class Meta:
        model = EquipmentHistory
        fields = "__all__"
