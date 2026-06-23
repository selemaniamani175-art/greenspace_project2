from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse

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


# ==========================================
# DASHBOARD
# ==========================================

@login_required
def dashboard(request):

    total_spaces = GreenSpace.objects.count()

    total_incidents = Incident.objects.count()

    danger_sites = GreenSpace.objects.filter(
        condition_score__lt=40
    )

    warning_sites = GreenSpace.objects.filter(
        condition_score__gte=40,
        condition_score__lt=70
    )

    healthy_sites = GreenSpace.objects.filter(
        condition_score__gte=70
    )

    greenspaces = GreenSpace.objects.all()

    incidents = Incident.objects.order_by(
        '-date_reported'
    )[:10]

    park_count = GreenSpace.objects.filter(
        greenspace_type='park'
    ).count()

    garden_count = GreenSpace.objects.filter(
        greenspace_type='garden'
    ).count()

    wetland_count = GreenSpace.objects.filter(
        greenspace_type='wetland'
    ).count()

    corridor_count = GreenSpace.objects.filter(
        greenspace_type='corridor'
    ).count()

    healthy_count = healthy_sites.count()

    warning_count = warning_sites.count()

    danger_count = danger_sites.count()

    if total_spaces > 0:

        avg_score = round(
            sum(
                site.condition_score
                for site in greenspaces
            ) / total_spaces,
            1
        )

    else:

        avg_score = 0

    context = {

        'total_spaces': total_spaces,
        'total_incidents': total_incidents,

        'danger_sites': danger_sites,
        'warning_sites': warning_sites,
        'healthy_sites': healthy_sites,

        'danger_count': danger_count,
        'warning_count': warning_count,
        'healthy_count': healthy_count,

        'park_count': park_count,
        'garden_count': garden_count,
        'wetland_count': wetland_count,
        'corridor_count': corridor_count,

        'average_score': avg_score,

        'greenspaces': greenspaces,
        'incidents': incidents,
    }

    return render(
        request,
        'dashboard.html',
        context
    )


# ==========================================
# ALERTS
# ==========================================

@login_required
def alerts(request):

    danger_sites = GreenSpace.objects.filter(
        condition_score__lt=40
    )

    return render(
        request,
        'alerts.html',
        {
            'danger_sites': danger_sites
        }
    )


# ==========================================
# GREENSPACE LIST
# ==========================================

@login_required
def greenspace_list(request):

    greenspaces = GreenSpace.objects.all()

    return render(
        request,
        'greenspace_list.html',
        {
            'greenspaces': greenspaces
        }
    )


# ==========================================
# INCIDENT LIST
# ==========================================

@login_required
def incident_list(request):

    incidents = Incident.objects.order_by(
        '-date_reported'
    )

    return render(
        request,
        'incident_list.html',
        {
            'incidents': incidents
        }
    )


# ==========================================
# CONDITION HISTORY
# ==========================================

@login_required
def condition_history(request):

    history = ConditionHistory.objects.order_by(
        '-change_date'
    )

    return render(
        request,
        'condition_history.html',
        {
            'history': history
        }
    )


# ==========================================
# REPORTS
# ==========================================

@login_required
def reports(request):

    total_spaces = GreenSpace.objects.count()

    total_incidents = Incident.objects.count()

    danger_sites = GreenSpace.objects.filter(
        condition_score__lt=40
    ).count()

    warning_sites = GreenSpace.objects.filter(
        condition_score__gte=40,
        condition_score__lt=70
    ).count()

    healthy_sites = GreenSpace.objects.filter(
        condition_score__gte=70
    ).count()

    context = {

        'total_spaces': total_spaces,
        'total_incidents': total_incidents,
        'danger_sites': danger_sites,
        'warning_sites': warning_sites,
        'healthy_sites': healthy_sites,
    }

    return render(
        request,
        'reports.html',
        context
    )


# ==========================================
# API SUMMARY
# ==========================================

@login_required
def api_summary(request):

    data = {

        "greenspaces":
        GreenSpace.objects.count(),

        "incidents":
        Incident.objects.count(),

        "danger_sites":
        GreenSpace.objects.filter(
            condition_score__lt=40
        ).count(),

        "warning_sites":
        GreenSpace.objects.filter(
            condition_score__gte=40,
            condition_score__lt=70
        ).count(),

        "healthy_sites":
        GreenSpace.objects.filter(
            condition_score__gte=70
        ).count()
    }

    return JsonResponse(data)


# ==========================================
# REST API
# ==========================================

class GreenSpaceViewSet(viewsets.ModelViewSet):

    queryset = GreenSpace.objects.all()

    serializer_class = GreenSpaceSerializer


class IncidentViewSet(viewsets.ModelViewSet):

    queryset = Incident.objects.all()

    serializer_class = IncidentSerializer


class ConditionHistoryViewSet(viewsets.ModelViewSet):

    queryset = ConditionHistory.objects.all()

    serializer_class = ConditionHistorySerializer