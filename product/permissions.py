from rest_framework.permissions import BasePermission


class IsModerator(BasePermission):
    """
    Модератор:
    - is_staff == True
    - может GET, PUT, PATCH, DELETE
    - НЕ может POST
    """

    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False

        if not request.user.is_staff:
            return False

        if request.method == 'POST':
            return False

        return True
