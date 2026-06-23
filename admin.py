from django.contrib import admin

from .models import (
    GreenSpace,
    Incident,
    ConditionHistory
)


@admin.register(GreenSpace)
class GreenSpaceAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'greenspace_type',
        'ownership',
        'district',
        'condition_score'
    )

    search_fields = (
        'name',
        'district',
        'ward'
    )

    list_filter = (
        'greenspace_type',
        'ownership',
        'district'
    )


@admin.register(Incident)
class IncidentAdmin(admin.ModelAdmin):

    list_display = (
        'greenspace',
        'incident_type',
        'date_reported'
    )

    search_fields = (
        'incident_type',
        'description'
    )

    list_filter = (
        'incident_type',
        'date_reported'
    )


@admin.register(ConditionHistory)
class ConditionHistoryAdmin(admin.ModelAdmin):

    list_display = (
        'greenspace',
        'old_score',
        'new_score',
        'change_date'
    )

    search_fields = (
        'greenspace__name',
    )

    list_filter = (
        'change_date',
    )