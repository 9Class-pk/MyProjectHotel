from rest_framework import permissions


class CheckRole(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.user.role == 'client':
            return True
        return False

class CheckAuthorReview(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return obj.user == request.user



class IsOwnerOrReadOnly(permissions.BasePermission):
    """
    Только владельцы могут создавать и редактировать свои отели.
    Клиенты могут только читать.
    """

    def has_permission(self, request, view):
        # Создание разрешено только аутентифицированным владельцам
        if request.user.role == 'owner':
            return True
        else:
        # Чтение доступно всем аутентифицированным пользователям
            return False

    def has_object_permission(self, request, view, obj):
        # SAFE_METHODS (GET, HEAD, OPTIONS) разрешены всем
        if request.method in permissions.SAFE_METHODS:
            return True
        # Изменять/удалять может только владелец отеля
        return obj.owner == request.user


class IsOwner(permissions.BasePermission):

    def has_object_permission(self, request, view, obj):
        if request.user.is_superuser:
            return True
        if request.method in permissions.SAFE_METHODS:
            return True
        # Изменять может только владелец
        return obj.owner == request.user

