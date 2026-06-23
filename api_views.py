from rest_framework import viewsets

from .models import (
    GreenSpace,
    Incident,
    ConditionHistory
)

from .serializers import (
    GreenSpaceSerializer,
    IncidentSerializer,
    ConditionHistorySerializer
)


class GreenSpaceViewSet(viewsets.ModelViewSet):

    queryset = GreenSpace.objects.all()
    serializer_class = GreenSpaceSerializer


class IncidentViewSet(viewsets.ModelViewSet):

    queryset = Incident.objects.all()
    serializer_class = IncidentSerializer


class ConditionHistoryViewSet(viewsets.ModelViewSet):

    queryset = ConditionHistory.objects.all()
    serializer_class = ConditionHistorySerializer