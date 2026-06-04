from django.db import models

# Create your models here.
from django.db import models
from django.conf import settings


class Document(models.Model):

    title = models.CharField(
        max_length=255
    )

    file = models.FileField(
        upload_to='documents/'
    )

    content = models.TextField()

    vector_id = models.IntegerField(
        null=True,
        blank=True
    )

    uploaded_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )