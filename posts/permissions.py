
from rest_framework import permissions

class IsAuthor(permissions.BasePermission):
    """
    Разрешает редактировать/удалять только автору объекта.
    """
    def has_object_permission(self, request, view, obj):
        return obj.author == request.user
