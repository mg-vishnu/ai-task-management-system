from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from .serializers import UserSerializer
from rest_framework_simplejwt.views import (
    TokenObtainPairView
)

from logs.utils import create_log

class ProfileView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):
        serializer = UserSerializer(request.user)

        return Response(serializer.data)
class CustomLoginView(
    TokenObtainPairView
):

    def post(
        self,
        request,
        *args,
        **kwargs
    ):

        response = super().post(
            request,
            *args,
            **kwargs
        )

        username = request.data.get(
            "username"
        )

        from .models import User

        try:

            user = User.objects.get(
                username=username
            )

            create_log(
                user,
                "LOGIN",
                "User logged in"
            )

        except:
            pass

        return response