from datetime import datetime, timedelta

import pytest
from django.urls import reverse
from rest_framework import status

from consultations.models import Consultation
from tests.fixtures import (  # noqa
    api_client,
    admin_user,
    doctor_user,
    patient_user,
    clinic,
    auth_client,
    additional_doctor_user,
    additional_patient_user
)


@pytest.mark.django_db
def test_admin_can_create_consultation_any_status(
    auth_client,
    admin_user,
    doctor_user,
    patient_user,
    clinic
):
    client = auth_client(admin_user)

    payload = {
        "doctor": doctor_user.id,
        "patient": patient_user.id,
        "status": "confirmed",
        "clinic": clinic.id,
        "start_time": datetime.now().isoformat(),
        "end_time": (datetime.now() + timedelta(hours=1)).isoformat()
    }
    resp = client.post(reverse("consultation-list"), payload, format="json")
    assert resp.status_code == status.HTTP_201_CREATED
    assert resp.data["status"] == "confirmed"


@pytest.mark.django_db
def test_doctor_can_create_only_with_self(
    auth_client,
    doctor_user,
    patient_user,
    clinic
):
    client = auth_client(doctor_user)
    payload = {
        "patient": patient_user.id,
        "doctor": 123523423,
        "status": "confirmed",
        "clinic": clinic.id,
        "start_time": datetime.now().isoformat(),
        "end_time": (datetime.now() + timedelta(hours=1)).isoformat()
    }
    resp = client.post(reverse("consultation-list"), payload, format="json")
    assert resp.status_code == status.HTTP_201_CREATED
    assert resp.data["doctor"] == doctor_user.id
    assert resp.data["status"] == "pending"


@pytest.mark.django_db
def test_patient_can_create_only_for_self(
    auth_client,
    patient_user,
    doctor_user,
    clinic
):
    client = auth_client(patient_user)
    payload = {
        "patient": 5124124,
        "doctor": doctor_user.id,
        "status": "confirmed",
        "clinic": clinic.id,
        "start_time": datetime.now().isoformat(),
        "end_time": (datetime.now() + timedelta(hours=1)).isoformat()
    }
    resp = client.post(reverse("consultation-list"), payload, format="json")
    assert resp.status_code == status.HTTP_201_CREATED
    assert resp.data["patient"] == patient_user.id
    assert resp.data["status"] == "pending"


@pytest.mark.django_db
def test_end_time_must_be_greater_than_start_time(
    auth_client,
    admin_user,
    doctor_user,
    patient_user,
    clinic
):
    client = auth_client(admin_user)
    payload = {
        "doctor": doctor_user.id,
        "patient": patient_user.id,
        "status": "confirmed",
        "clinic": clinic.id,
        "start_time": datetime.now().isoformat(),
        "end_time": (datetime.now() - timedelta(hours=1)).isoformat()
    }
    resp = client.post(reverse("consultation-list"), payload, format="json")
    assert resp.status_code == status.HTTP_400_BAD_REQUEST


@pytest.mark.django_db
def test_admin_can_update_any_consultation(
    auth_client,
    admin_user,
    doctor_user,
    patient_user,
    clinic
):
    consultation = Consultation.objects.create(
        doctor=doctor_user,
        patient=patient_user,
        status="pending",
        clinic=clinic,
        start_time=datetime.now(),
        end_time=datetime.now() + timedelta(hours=1)
    )
    client = auth_client(admin_user)
    payload = {"status": "confirmed"}
    resp = client.post(
        reverse(
            "consultation-change-status",
            args=[consultation.id]
        ),
        payload,
        format="json"
    )
    assert resp.status_code == status.HTTP_200_OK
    assert resp.data["status"] == "confirmed"


@pytest.mark.django_db
def test_doctor_cannot_change_status(
    auth_client,
    doctor_user,
    patient_user,
    clinic
):
    consultation = Consultation.objects.create(
        doctor=doctor_user,
        patient=patient_user,
        status="pending",
        clinic=clinic,
        start_time=datetime.now(),
        end_time=datetime.now() + timedelta(hours=1)
    )
    client = auth_client(doctor_user)
    payload = {"status": "confirmed"}
    resp = client.post(
        reverse(
            "consultation-change-status",
            args=[consultation.id]
        ),
        payload,
        format="json"
    )
    assert resp.status_code == status.HTTP_403_FORBIDDEN


@pytest.mark.django_db
def test_patient_cannot_change_status(
    auth_client,
    patient_user,
    doctor_user,
    clinic
):
    consultation = Consultation.objects.create(
        doctor=doctor_user,
        patient=patient_user,
        status="pending",
        clinic=clinic,
        start_time=datetime.now(),
        end_time=datetime.now() + timedelta(hours=1)
    )
    client = auth_client(patient_user)
    payload = {"status": "confirmed"}
    resp = client.post(
        reverse(
            "consultation-change-status",
            args=[consultation.id]
        ),
        payload,
        format="json"
    )
    assert resp.status_code == status.HTTP_403_FORBIDDEN


@pytest.mark.django_db
def test_admin_can_delete_any_consultation(
    auth_client,
    admin_user,
    doctor_user,
    patient_user,
    clinic
):
    consultation = Consultation.objects.create(
        doctor=doctor_user,
        patient=patient_user,
        status="pending",
        clinic=clinic,
        start_time=datetime.now(),
        end_time=datetime.now() + timedelta(hours=1)
    )
    client = auth_client(admin_user)
    resp = client.delete(reverse("consultation-detail", args=[consultation.id]))
    assert resp.status_code == status.HTTP_204_NO_CONTENT


@pytest.mark.django_db
def test_doctor_can_delete_only_own_consultation(
    auth_client,
    doctor_user,
    additional_doctor_user,
    patient_user,
    clinic
):
    consultation1 = Consultation.objects.create(
        doctor=doctor_user,
        patient=patient_user,
        status="pending",
        clinic=clinic,
        start_time=datetime.now(),
        end_time=datetime.now() + timedelta(hours=1)
    )
    client = auth_client(doctor_user)
    resp1 = client.delete(reverse("consultation-detail", args=[consultation1.id]))
    assert resp1.status_code == status.HTTP_204_NO_CONTENT

    consultation2 = Consultation.objects.create(
        doctor=additional_doctor_user,
        patient=patient_user,
        status="pending",
        clinic=clinic,
        start_time=datetime.now(),
        end_time=datetime.now() + timedelta(hours=1)
    )
    resp2 = client.delete(reverse("consultation-detail", args=[consultation2.id]))
    assert resp2.status_code == status.HTTP_404_NOT_FOUND


@pytest.mark.django_db
def test_patient_can_delete_only_own_consultation(
    auth_client,
    patient_user,
    additional_patient_user,
    doctor_user,
    clinic
):
    consultation = Consultation.objects.create(
        doctor=doctor_user,
        patient=patient_user,
        status="pending",
        clinic=clinic,
        start_time=datetime.now(),
        end_time=datetime.now() + timedelta(hours=1)
    )
    client = auth_client(patient_user)
    resp1 = client.delete(reverse("consultation-detail", args=[consultation.id]))
    assert resp1.status_code == status.HTTP_204_NO_CONTENT

    consultation2 = Consultation.objects.create(
        doctor=doctor_user,
        patient=additional_patient_user,
        status="pending",
        clinic=clinic,
        start_time=datetime.now(),
        end_time=datetime.now() + timedelta(hours=1)
    )
    resp2 = client.delete(reverse("consultation-detail", args=[consultation2.id]))
    assert resp2.status_code == status.HTTP_404_NOT_FOUND


@pytest.mark.django_db
def test_filter_and_search(
    auth_client,
    admin_user,
    doctor_user,
    patient_user,
    additional_patient_user,
    clinic
):
    patient_user.first_name = "Иван12336134"
    patient_user.last_name = "Иванов12336134"
    patient_user.save()

    Consultation.objects.create(
        doctor=doctor_user,
        patient=patient_user,
        status="pending",
        clinic=clinic,
        start_time=datetime.now(),
        end_time=datetime.now() + timedelta(hours=1)
    )
    Consultation.objects.create(
        doctor=doctor_user,
        patient=additional_patient_user,
        status="confirmed",
        clinic=clinic,
        start_time=datetime.now(),
        end_time=datetime.now() + timedelta(hours=1)
    )

    client = auth_client(admin_user)

    resp = client.get(reverse("consultation-list"), {"status": "pending"})
    assert resp.status_code == status.HTTP_200_OK
    assert all(c["status"] == "pending" for c in resp.data)

    resp = client.get(reverse("consultation-list"), {"search": "Иван12336134"})
    print("Вот че получаю", resp.json())
    assert resp.status_code == status.HTTP_200_OK
    assert patient_user.id in (cons.get("patient") for cons in resp.data)

    resp = client.get(reverse("consultation-list"), {"ordering": "-start_time"})
    assert resp.status_code == status.HTTP_200_OK
