from rest_framework import serializers
from .models import Consultation
from users.models import UserModel


class ConsultationSerializer(serializers.ModelSerializer):
    doctor = serializers.PrimaryKeyRelatedField(
        queryset=UserModel.objects.filter(role="doctor"),
        required=False
    )
    patient = serializers.PrimaryKeyRelatedField(
        queryset=UserModel.objects.filter(role="patient"),
        required=False
    )

    class Meta:
        model = Consultation
        fields = '__all__'

    def to_internal_value(self, data):
        data = data.copy()

        request = self.context.get('request')
        if request and hasattr(request, "user"):
            role = getattr(request.user, 'role', None)
            if role == 'doctor':
                data.pop('doctor', None)
            if role == 'patient':
                data.pop('patient', None)

        return super().to_internal_value(data)

    def validate(self, attrs):
        request = self.context.get('request')
        user = getattr(request, 'user', None)

        start_time = attrs.get('start_time')
        end_time = attrs.get('end_time')
        if (
            end_time is not None
            and
            start_time is not None
            and
            end_time <= start_time
        ):
            raise serializers.ValidationError(
                {'error': 'consultation cannot start after it ends'}
            )

        if user and getattr(user, 'role', None) == 'doctor':
            if not attrs.get('patient'):
                raise serializers.ValidationError(
                    {'error': 'patient id required'}
                )

        if user and getattr(user, 'role', None) == 'patient':
            if not attrs.get('doctor'):
                raise serializers.ValidationError(
                    {'error': 'patient id required'}
                )

        if user and getattr(user, 'role', None) == 'admin':
            if not attrs.get('doctor') or not attrs.get('patient'):
                raise serializers.ValidationError(
                    {'error': 'patient and doctor ids required'}
                )

        return attrs

    def create(self, validated_data):
        request = self.context.get('request')
        user = getattr(request, 'user', None)

        if user and getattr(user, 'role', None) == 'doctor':
            validated_data['doctor'] = user
            validated_data['status'] = Consultation.Status.PENDING

        if user and getattr(user, 'role', None) == 'patient':
            validated_data['patient'] = user
            validated_data['status'] = Consultation.Status.PENDING

        return super().create(validated_data)
