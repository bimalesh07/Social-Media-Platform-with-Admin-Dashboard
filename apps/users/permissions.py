from rest_framework.permissions import BasePermission

class IsAdmin(BasePermission):
    meassage = 'Only admin users are allowed'

    def has_permission(self, request, view):
        return (
            request.user and request.user.is_authenticate and request.user.role =='admin'
        )
    
class IsOwnerOrAdmin(BasePermission):
      def has_object_permission(self, request, view, obj):
        if request.user.role == 'admin':
            return True
        if hasattr(obj, 'user'):
            return obj.user == request.user
        return obj == request.user

class IsNotBanned(BasePermission):
    message = 'Your account has been banned'
    def has_permission(self, request, view):
        return (
            request.user and
            request.user.is_authenticated and
            not request.user.is_banned
        )