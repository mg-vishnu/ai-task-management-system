from django.db import models
from django.conf import settings


class ActivityLog(models.Model):
    ACTION_CHOICES = (
        ('LOGIN', 'LOGIN'),
        ('TASK_UPDATE', 'TASK_UPDATE'),
        ('DOCUMENT_UPLOAD', 'DOCUMENT_UPLOAD'),
        ('SEARCH', 'SEARCH'),
    )

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    action = models.CharField(
        max_length=50,
        choices=ACTION_CHOICES
    )

    details = models.TextField(
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.user.username} - {self.action}"
