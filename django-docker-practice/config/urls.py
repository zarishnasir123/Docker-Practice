from django.urls import path
from django.http import JsonResponse
import os


def home(request):
    return JsonResponse({
        "message": "Live code changes are working",
        "environment": os.getenv("APP_ENV", "local")
    })


urlpatterns = [
    path("", home),
]