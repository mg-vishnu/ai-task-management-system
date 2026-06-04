from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from tasks.models import Task
from search.models import SearchHistory

class AnalyticsView(
    APIView
):

    permission_classes = [
        IsAuthenticated
    ]

    def get(
        self,
        request
    ):

        total_tasks = (
            Task.objects.count()
        )

        completed_tasks = (
            Task.objects.filter(
                status="Completed"
            ).count()
        )

        pending_tasks = (
            Task.objects.filter(
                status="Pending"
            ).count()
        )

        total_searches = (
            SearchHistory.objects.count()
        )

        search_counts = {}

        for item in SearchHistory.objects.all():

            query = item.query.lower()

            search_counts[query] = (
                search_counts.get(
                    query,
                    0
                ) + 1
            )

        most_searched_query = None

        if search_counts:

            most_searched_query = max(
                search_counts,
                key=search_counts.get
            )

        return Response({

            "total_tasks":
                total_tasks,

            "completed_tasks":
                completed_tasks,

            "pending_tasks":
                pending_tasks,

            "total_searches":
                total_searches,

            "most_searched_query":
                most_searched_query

        })