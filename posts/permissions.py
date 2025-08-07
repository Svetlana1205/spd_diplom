from rest_framework import permissions

class IsAuthor(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.author == request.user


def get_permissions(self):
    if self.action in ['update', 'partial_update', 'destroy']:
        return [IsAuthor()]
    return [permission() for permission in self.permission_classes]