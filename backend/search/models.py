from django.db import models

# Create your models here.
from django.db import models
from django.conf import settings


class SearchHistory(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    query = models.TextField()

    searched_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.query