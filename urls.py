from django.urls import path, include

from rest_framework.routers import DefaultRouter

from .views import (
    dashboard,
    alerts,
    greenspace_list,
    incident_list,
    condition_history,
    reports,
    api_summary,
    GreenSpaceViewSet,
    IncidentViewSet,
    ConditionHistoryViewSet,
)

router = DefaultRouter()

router.register(
    r'greenspaces',
    GreenSpaceViewSet
)

router.register(
    r'incidents',
    IncidentViewSet
)

router.register(
    r'history',
    ConditionHistoryViewSet
)

urlpatterns = [

    path('', dashboard, name='dashboard'),

    path('alerts/', alerts, name='alerts'),

    path(
        'greenspaces-list/',
        greenspace_list,
        name='greenspace_list'
    ),

    path(
        'incidents-list/',
        incident_list,
        name='incident_list'
    ),

    path(
        'history-list/',
        condition_history,
        name='condition_history'
    ),

    path(
        'reports/',
        reports,
        name='reports'
    ),

    path(
        'api-summary/',
        api_summary,
        name='api_summary'
    ),

    path(
        'api/',
        include(router.urls)
    ),
]