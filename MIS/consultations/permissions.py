from rest_framework import permissions


class CheckConsultationOwner(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated

    def has_object_permission(self, request, view, obj):
        if request.user.role == 'admin':
            return True

        if request.user.role == 'doctor':
            return obj.doctor == request.user

        if request.user.role == 'patient':
            return obj.patient == request.user

        return False
