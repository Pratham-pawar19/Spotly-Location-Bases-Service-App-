from django.db import models
from django.contrib.gis.db import models
from django.contrib.auth.models import User


class Place(models.Model):
    # user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="places_for_user",
        null=True,  # <-- unique name
    )
    name = models.CharField(max_length=200)
    category = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    location = models.PointField(srid=4326)  # GIS field
    created_at = models.DateTimeField(auto_now_add=True)
    created_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="places_created",
        null=True,
        blank=True,  # <-- unique name
    )
    # created_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True)

    def __str__(self):
        return self.name
