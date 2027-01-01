from django.urls import path
from django.http import JsonResponse
import os


def home(request):
    return JsonResponse({
        "message": "Django backend is running",
        "environment": os.getenv("APP_ENV", "local")
    })


urlpatterns = [
    path("", home),
]