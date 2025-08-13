from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.permissions import IsAdminUser
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import Appointment, Doctor
from .serializers import AppointmentSerializer, DoctorSerializer
from .permissions import IsOwnerOrStaff

class AppointmentViewSet(viewsets.ModelViewSet):
    """
    Patients (Token): create & list their own
    Doctors: list appointments assigned to them
    Staff/Admins: full access
    Approve/Reject endpoints restricted to staff/admins
    """
    serializer_class = AppointmentSerializer
    permission_classes = [IsOwnerOrStaff]

    def get_queryset(self):
        user = self.request.user
        qs = Appointment.objects.all()
        if user.is_staff:
            return qs
        # If doctor
        try:
            doctor = user.doctor_profile
            return qs.filter(doctor=doctor)
        except Doctor.DoesNotExist:
            # Otherwise treat as patient
            return qs.filter(patient=user)

    def perform_create(self, serializer):
        # Patients booking must pick an existing Doctor id
        serializer.save()

    @action(detail=True, methods=['post'], permission_classes=[IsAdminUser])
    def approve(self, request, pk=None):
        appt = self.get_object()
        appt.status = Appointment.Status.APPROVED
        appt.save(update_fields=['status'])
        return Response({'status': appt.status})

    @action(detail=True, methods=['post'], permission_classes=[IsAdminUser])
    def reject(self, request, pk=None):
        appt = self.get_object()
        appt.status = Appointment.Status.REJECTED
        appt.save(update_fields=['status'])
        return Response({'status': appt.status})

class DoctorViewSet(viewsets.ReadOnlyModelViewSet):
    """
    Simple helper to list doctors (so patients know who to book with).
    Staff can see all; anyone authenticated can read.
    """
    queryset = Doctor.objects.select_related('user').all()
    serializer_class = DoctorSerializer
