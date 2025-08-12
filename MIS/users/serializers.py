from rest_framework import serializers

from clinics.models import Clinic
from .models import UserModel


class UserRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    clinics = serializers.PrimaryKeyRelatedField(
        many=True, queryset=Clinic.objects.all(), required=False
    )

    class Meta:
        model = UserModel
        fields = (
            'id',
            'first_name',
            'last_name',
            'patronymic',
            'email',
            'phone',
            'role',
            'password',
            'specialization',
            'clinics'
        )

    def validate(self, attrs):
        required_fields = ['first_name', 'last_name', 'patronymic', 'email']

        for field in required_fields:
            if not attrs.get(field):
                raise serializers.ValidationError({field: f"{field} is required"})

        role = attrs.get('role', None)
        specialization = attrs.get('specialization', None)
        clinics = attrs.get('clinics', [])
        phone = attrs.get('phone', None)

        if role == self.Meta.model.Roles.DOCTOR:
            if not specialization:
                raise serializers.ValidationError({
                    'error': 'specialization is required for doctors'
                })
            if not clinics:
                raise serializers.ValidationError({
                    'error': 'doctor must be related to at least one clinic'
                })
        else:
            attrs['specialization'] = None
            attrs['clinics'] = []

        if role == self.Meta.model.Roles.PATIENT:
            if not phone:
                raise serializers.ValidationError({
                    'error': 'phone is required for patients'
                })

        return attrs

    def create(self, validated_data):
        clinics = validated_data.pop('clinics', [])
        password = validated_data.pop('password')
        user = UserModel(**validated_data)
        user.username = validated_data.get("email")
        user.set_password(password)
        user.save()
        if clinics:
            user.clinics.set(clinics)
        return user
