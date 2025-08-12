import pytest
from django.urls import reverse
from rest_framework.test import APIClient

from clinics.models import Clinic
from users.models import UserModel


@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def admin_user(db):
    return UserModel.objects.create_user(
        username="admin@example.com",
        email="admin@example.com",
        password="adminpass",
        first_name="Админ",
        last_name="Админов",
        patronymic="Админович",
        role="admin"
    )


@pytest.fixture
def doctor_user(db):
    return UserModel.objects.create_user(
        username="doc@example.com",
        email="doc@example.com",
        password="docpass",
        role="doctor",
        first_name="Айболит",
        last_name="Иван",
        patronymic="Алексеевич",
        specialization="Ортопед"
    )


@pytest.fixture
def additional_doctor_user(db):
    return UserModel.objects.create_user(
        username="add_doc@example.com",
        email="add_doc@example.com",
        password="docpass",
        role="doctor",
        first_name="Алексей",
        last_name="Березин",
        patronymic="Дмитриевич",
        specialization="Хирург"
    )


@pytest.fixture
def patient_user(db):
    return UserModel.objects.create_user(
        username="patient@example.com",
        email="patient@example.com",
        password="patientpass",
        first_name="Плоскостопин",
        last_name="Евграф",
        patronymic="Алексеевич",
        role="patient"
    )


@pytest.fixture
def additional_patient_user(db):
    return UserModel.objects.create_user(
        username="add_patient@example.com",
        email="add_patient@example.com",
        password="patientpass",
        first_name="Никита",
        last_name="Капустин",
        patronymic="Отчество",
        role="patient"
    )


@pytest.fixture
def clinic(db):
    return Clinic.objects.create(
            name="Клиника 1",
            legal_address="ЮрАдрес1",
            physical_address="ФизАдрес1"
        )


@pytest.fixture
def auth_client(api_client):
    def _login(user):
        resp = api_client.post(reverse("token_obtain_pair"), {
            "email": user.email,
            "password": "adminpass" if user.role == "admin" else (
                "docpass" if user.role == "doctor" else "patientpass"
            )
        })
        token = resp.data["access"]
        api_client.credentials(HTTP_AUTHORIZATION=f"Bearer {token}")
        return api_client
    return _login
