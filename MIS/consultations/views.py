from rest_framework import viewsets, filters, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend

from .models import Consultation
from .serializers import ConsultationSerializer
from .permissions import CheckConsultationOwner


class ConsultationViewSet(viewsets.ModelViewSet):
    queryset = Consultation.objects.all()
    serializer_class = ConsultationSerializer
    permission_classes = [CheckConsultationOwner]

    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter,
    ]

    ordering_fields = ['created_at']

    search_fields = [
        'doctor__first_name',
        'doctor__last_name',
        'doctor__patronymic',
        'patient__first_name',
        'patient__last_name',
        'patient__patronymic',
    ]

    filterset_fields = [
        'status',
    ]

    def get_queryset(self):
        user = self.request.user
        qs = super().get_queryset()

        status_filter = self.request.query_params.get('status')
        if status_filter:
            qs = qs.filter(status=status_filter)

        if user.role == 'admin':
            return qs

        if user.role == 'doctor':
            return qs.filter(doctor=user)

        if user.role == 'patient':
            return qs.filter(patient=user)

        return Consultation.objects.none()

    def perform_create(self, serializer):
        user = self.request.user

        if user.role == 'doctor':
            serializer.save(doctor=user)
        elif user.role == 'patient':
            serializer.save(patient=user)
        else:
            serializer.save()

    @action(detail=True, methods=['post'], permission_classes=[IsAuthenticated])
    def change_status(self, request, pk=None):
        if request.user.role != 'admin':
            return Response(
                {"error": "only admins are allowed to change consultation status"},
                status=status.HTTP_403_FORBIDDEN
            )

        consultation = self.get_object()
        new_status = request.data.get("status")

        if new_status not in dict(Consultation.Status.choices):
            return Response(
                {"error": "status not allowed"},
                status=status.HTTP_400_BAD_REQUEST
            )

        consultation.status = new_status
        consultation.save()
        serializer = self.get_serializer(consultation)
        return Response(serializer.data)
