from django.shortcuts import render

# Create your views here.
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from .models import Task
from .serializers import TaskSerializer

from accounts.permissions import IsAdmin
from logs.utils import create_log

class TaskCreateView(
    generics.CreateAPIView
):

    queryset = Task.objects.all()
    serializer_class = TaskSerializer

    permission_classes = [
        IsAuthenticated
        
    ]

    def perform_create(
        self,
        serializer
    ):

        task = serializer.save(
            assigned_by=self.request.user
        )

        create_log(
            self.request.user,
            "TASK_CREATE",
            f"Created task: {task.title}"
        )

class TaskListView(
    generics.ListAPIView
):

    serializer_class = TaskSerializer

    permission_classes = [
        IsAuthenticated
    ]

    def get_queryset(self):

        queryset = Task.objects.all()

        status = self.request.GET.get(
            "status"
        )

        assigned_to = self.request.GET.get(
            "assigned_to"
        )

        if status:
            queryset = queryset.filter(
                status=status
            )

        if assigned_to:
            queryset = queryset.filter(
                assigned_to=assigned_to
            )

        return queryset

class TaskUpdateView(
    generics.UpdateAPIView
):

    queryset = Task.objects.all()

    serializer_class = TaskSerializer

    permission_classes = [
        IsAuthenticated
    ]

def perform_create(
    self,
    serializer
):

    task = serializer.save(
        assigned_by=self.request.user
    )

    create_log(
        self.request.user,
        "TASK_CREATE",
        f"Created task: {task.title}"
    )

class TaskUpdateView(
    generics.UpdateAPIView
):

    queryset = Task.objects.all()
    serializer_class = TaskSerializer

    permission_classes = [
        IsAuthenticated
    ]

    def perform_update(
        self,
        serializer
    ):

        task = serializer.save()

        create_log(
            self.request.user,
            "TASK_UPDATE",
            f"{task.title} marked {task.status}"
        )