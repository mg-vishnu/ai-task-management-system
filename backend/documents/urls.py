from django.urls import path

from .views import (
    DocumentUploadView,
    DocumentListView
)

urlpatterns = [

    path(
        "",
        DocumentListView.as_view()
    ),

    path(
        "upload/",
        DocumentUploadView.as_view()
    ),

]