from rest_framework.routers import DefaultRouter
from .views import ConsultationViewSet

router = DefaultRouter(trailing_slash=False)

router.register(r'consultations', ConsultationViewSet, basename='consultation')
