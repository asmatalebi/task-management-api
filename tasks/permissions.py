from collections.abc import Mapping

from rest_framework.permissions import BasePermission, SAFE_METHODS

class TaskAccessPermission(BasePermission):
    def has_object_permission(self, request, view, obj):
        if obj.created_by_id == request.user.id:
            return True
        if obj.assigned_to_id == request.user.id:
            return request.method in SAFE_METHODS or (
                request.method == "PATCH"
                and isinstance(request.data, Mapping)
                and set(request.data.keys()) == {"status"}
            )
        return False
