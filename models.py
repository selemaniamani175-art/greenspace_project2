from django.db import models
from django.contrib.auth.models import User


# ==========================================
# GREEN SPACE MODEL
# ==========================================

class GreenSpace(models.Model):

    GREENSPACE_TYPES = [

        ('park', 'Park'),
        ('wetland', 'Wetland'),
        ('garden', 'Garden'),
        ('corridor', 'Corridor'),

    ]

    OWNERSHIP_TYPES = [

        ('public', 'Public'),
        ('private', 'Private'),

    ]

    name = models.CharField(max_length=200)

    greenspace_type = models.CharField(
        max_length=50,
        choices=GREENSPACE_TYPES
    )

    ownership = models.CharField(
        max_length=50,
        choices=OWNERSHIP_TYPES
    )

    ward = models.CharField(max_length=100)

    district = models.CharField(max_length=100)

    area_size = models.FloatField()

    latitude = models.FloatField()

    longitude = models.FloatField()

    condition_score = models.IntegerField(default=100)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


# ==========================================
# INCIDENT MODEL
# ==========================================

class Incident(models.Model):

    INCIDENT_TYPES = [

        ('dumping', 'Illegal Dumping'),
        ('encroachment', 'Encroachment'),
        ('vegetation_removal', 'Vegetation Removal'),

    ]

    greenspace = models.ForeignKey(
        GreenSpace,
        on_delete=models.CASCADE,
        related_name='incidents'
    )

    reported_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    incident_type = models.CharField(
        max_length=100,
        choices=INCIDENT_TYPES
    )

    description = models.TextField()

    latitude = models.FloatField()

    longitude = models.FloatField()

    image = models.ImageField(
        upload_to='incidents/',
        blank=True,
        null=True
    )

    date_reported = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.greenspace.name} - {self.incident_type}"


# ==========================================
# CONDITION HISTORY MODEL
# ==========================================

class ConditionHistory(models.Model):

    greenspace = models.ForeignKey(
        GreenSpace,
        on_delete=models.CASCADE,
        related_name='history'
    )

    old_score = models.IntegerField()

    new_score = models.IntegerField()

    change_date = models.DateTimeField(
        auto_now_add=True
    )

    remarks = models.TextField(
        blank=True,
        null=True
    )

    def __str__(self):
        return f"{self.greenspace.name} ({self.old_score} -> {self.new_score})"