from django.urls import path

from .views import (
    TaskCreateView,
    TaskListView,
    TaskUpdateView
)

urlpatterns = [

    path(
        "",
        TaskListView.as_view(),
        name="task-list"
    ),

    path(
        "create/",
        TaskCreateView.as_view(),
        name="task-create"
    ),

    path(
        "<int:pk>/",
        TaskUpdateView.as_view(),
        name="task-update"
    ),

]