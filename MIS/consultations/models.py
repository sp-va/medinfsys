from django.db import models
from django.conf import settings


class Consultation(models.Model):
    class Status(models.TextChoices):
        CONFIRMED = 'confirmed'
        PENDING = 'pending'
        STARTED = 'started'
        COMPLETED = 'completed'
        PAID = 'paid'

    created_at = models.DateTimeField('created at', auto_now_add=True)
    start_time = models.DateTimeField('start time')
    end_time = models.DateTimeField('end time', null=True, blank=True)

    status = models.CharField(
        'status',
        max_length=10,
        choices=Status.choices,
        default=Status.PENDING
    )

    doctor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='doctor_consultations',
        limit_choices_to={'role': 'doctor'},
        verbose_name='doctor'
    )

    patient = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='patient_consultations',
        limit_choices_to={'role': 'patient'},
        verbose_name='patient'
    )

    clinic = models.ForeignKey(
        'clinics.Clinic',
        on_delete=models.CASCADE,
        related_name='consultations',
        verbose_name="clinic"
    )

    def __str__(self):
        return f"consultation {self.patient} at \
              {self.doctor} ({self.get_status_display()})"
