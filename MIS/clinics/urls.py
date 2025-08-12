from django.urls import path
from .views import clinics


urlpatterns = [
    path('', clinics, name='clinics'),
]
