from rest_framework.permissions import BasePermission

class IsOwnerOrStaff(BasePermission):
    """
    Allow if:
      - staff (is_staff)
      - the patient who owns the appointment
      - the assigned doctor (doctor.user)
    """
    def has_object_permission(self, request, view, obj):
        if request.user and request.user.is_staff:
            return True
        if hasattr(obj, 'patient') and obj.patient_id == request.user.id:
            return True
        if hasattr(obj, 'doctor') and getattr(obj.doctor, 'user_id', None) == request.user.id:
            return True
        return False
