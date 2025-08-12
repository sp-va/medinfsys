from rest_framework.decorators import api_view
from rest_framework.response import Response

from clinics.serializers import ClinicsSerializer
from clinics.models import Clinic


@api_view(['GET', 'POST'])
def clinics(request):
    if request.method == 'GET':
        clinics = Clinic.objects.all()
        serialized_clinics = ClinicsSerializer(clinics, many=True)
        return Response(serialized_clinics.data)

    if request.method == 'POST':
        name = request.data.get("name")
        legal_address = request.data.get("legal_address")
        physical_address = request.data.get("physical_address")

        add_clinic = Clinic.objects.create(
            name=name,
            legal_address=legal_address,
            physical_address=physical_address
        )

        return Response({"result": f"added clinic {add_clinic}"})
