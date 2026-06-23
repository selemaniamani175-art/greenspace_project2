from django.db import models


class GreenSpace(models.Model):

    GREENSPACE_TYPES = [
        ('park', 'Park'),
        ('wetland', 'Wetland'),
        ('corridor', 'Vegetated Corridor'),
        ('garden', 'Garden'),
        ('other', 'Other'),
    ]

    OWNERSHIP_TYPES = [
        ('public', 'Public'),
        ('private', 'Private'),
        ('community', 'Community'),
    ]

    name = models.CharField(max_length=100)
    type = models.CharField(max_length=50, choices=GREENSPACE_TYPES)
    ownership = models.CharField(max_length=50, choices=OWNERSHIP_TYPES)

    latitude = models.FloatField()
    longitude = models.FloatField()

    area_size = models.FloatField(help_text="Area in square meters", null=True, blank=True)

    condition_score = models.IntegerField(default=100)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Incident(models.Model):

    INCIDENT_TYPES = [
        ('dumping', 'Illegal Dumping'),
        ('encroachment', 'Encroachment'),
        ('vegetation', 'Vegetation Removal'),
        ('other', 'Other'),
    ]

    greenspace = models.ForeignKey(GreenSpace, on_delete=models.CASCADE, related_name='incidents')

    incident_type = models.CharField(max_length=20, choices=INCIDENT_TYPES)

    description = models.TextField()

    photo = models.ImageField(upload_to='incident_photos/', blank=True, null=True)

    date_reported = models.DateTimeField(auto_now_add=True)

    reported_by = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return f"{self.get_incident_type_display()} - {self.greenspace.name}"