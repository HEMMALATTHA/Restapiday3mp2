from rest_framework import serializers
from .models import Appointment, Doctor

class DoctorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Doctor
        fields = ['id', 'user', 'specialty']

class AppointmentSerializer(serializers.ModelSerializer):
    patient = serializers.ReadOnlyField(source='patient.id')  # auto from request.user
    doctor_name = serializers.ReadOnlyField(source='doctor.user.get_full_name')

    class Meta:
        model = Appointment
        fields = ['id', 'patient', 'doctor', 'doctor_name', 'scheduled_at', 'reason', 'status', 'created_at']
        read_only_fields = ['status', 'created_at']  # patients can’t set status

    def validate(self, attrs):
        # Optional: prevent past scheduling
        from django.utils import timezone
        if 'scheduled_at' in attrs and attrs['scheduled_at'] < timezone.now():
            raise serializers.ValidationError("scheduled_at must be in the future.")
        return attrs

    def create(self, validated_data):
        # Set patient as the authenticated user
        validated_data['patient'] = self.context['request'].user
        return super().create(validated_data)
