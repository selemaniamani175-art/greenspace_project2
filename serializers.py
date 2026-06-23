from rest_framework import serializers

from .models import (
    GreenSpace,
    Incident,
    ConditionHistory
)


class GreenSpaceSerializer(serializers.ModelSerializer):

    class Meta:
        model = GreenSpace
        fields = '__all__'


class IncidentSerializer(serializers.ModelSerializer):

    class Meta:
        model = Incident
        fields = '__all__'


class ConditionHistorySerializer(serializers.ModelSerializer):

    class Meta:
        model = ConditionHistory
        fields = '__all__'