from django.shortcuts import render
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from .models import ActivityLog
from .serializers import ActivityLogSerializer


class ActivityLogListView(
    generics.ListAPIView
):

    queryset = ActivityLog.objects.all()

    serializer_class = ActivityLogSerializer

    permission_classes = [
        IsAuthenticated
    ]