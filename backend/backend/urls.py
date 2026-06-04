from django.contrib import admin
from django.urls import path, include

from accounts.views import CustomLoginView

from rest_framework_simplejwt.views import (
    TokenRefreshView
)

urlpatterns = [

    path(
        'admin/',
        admin.site.urls
    ),

    path(
        'auth/login/',
        CustomLoginView.as_view()
    ),

    path(
        'auth/refresh/',
        TokenRefreshView.as_view()
    ),

    path(
        'accounts/',
        include('accounts.urls')
    ),

    path(
        'tasks/',
        include('tasks.urls')
    ),

    path(
        'documents/',
        include('documents.urls')
    ),

    path(
        'search/',
        include('search.urls')
    ),

    path(
        'logs/',
        include('logs.urls')
    ),

    path(
        'analytics/',
        include('analytics.urls')
    ),

]