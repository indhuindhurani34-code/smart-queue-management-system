from django.urls import path
from .views import feedback_api

urlpatterns = [
    path('feedback/', feedback_api),
]
