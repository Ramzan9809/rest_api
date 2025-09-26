from rest_framework import permissions

class IsAuthorPermission(permissions.BasePermission):
    """
    Разрешает редактировать/удалять объект только его автору.
    """
    def has_object_permission(self, request, view, obj):
        return obj.author == request.user
