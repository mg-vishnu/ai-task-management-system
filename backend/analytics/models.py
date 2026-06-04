from django.db import models

# Create your models here.
from django.db import models


class AnalyticsSnapshot(models.Model):
    total_tasks = models.IntegerField(default=0)
    completed_tasks = models.IntegerField(default=0)
    pending_tasks = models.IntegerField(default=0)

    created_at = models.DateTimeField(
        auto_now_add=True
    )