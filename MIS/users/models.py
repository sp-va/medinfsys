from django.db import models
from django.contrib.auth.models import AbstractUser


class UserModel(AbstractUser):
    class Roles(models.TextChoices):
        ADMIN = 'admin'
        DOCTOR = 'doctor'
        PATIENT = 'patient'

    role = models.CharField(
        "role",
        max_length=10,
        choices=Roles.choices,
        default=Roles.PATIENT
    )

    patronymic = models.CharField("patronymic", max_length=150, blank=True)

    specialization = models.CharField(
        "specialization",
        max_length=255,
        blank=True,
        null=True
    )
    clinics = models.ManyToManyField(
        'clinics.Clinic',
        related_name='doctors',
        blank=True,
        verbose_name='clinics',
    )

    phone = models.CharField("phone", max_length=20, blank=True)
    email = models.EmailField("e-mail", unique=True)

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["username", "first_name", "last_name"]

    def __str__(self):
        return f"{self.last_name} {self.first_name} ({self.get_role_display()})"

    @property
    def is_admin(self):
        return self.role == self.Roles.ADMIN

    @property
    def is_doctor(self):
        return self.role == self.Roles.DOCTOR

    @property
    def is_patient(self):
        return self.role == self.Roles.PATIENT
