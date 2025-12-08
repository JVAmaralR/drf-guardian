from django.urls import path
from drf_guardian.views import RegisterView

app_name = 'drf_guardian'

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
]