from rest_framework import permissions


class IsOrganizerOrReadOnly(permissions.BasePermission):
    """Only allow the organizer to edit or delete. Read is allowed for all."""

    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return obj.organizer == request.user
