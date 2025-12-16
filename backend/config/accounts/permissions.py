from rest_framework.permissions import BasePermission
from jose import jwt, JWTError
from django.conf import settings
from django.contrib.auth.models import User

class IsAuthenticated(BasePermission):
    """
    Allows access only to authenticated users with a valid access token.
    """

    def has_permission(self, request, view):
        auth_header = request.headers.get("Authorization")
        if not auth_header or not auth_header.startswith("Bearer "):
            return False

        token = auth_header.split(" ")[1]

        try:
            payload = jwt.decode(token, settings.JWT_SECRET_KEY, algorithms=[settings.JWT_ALGORITHM])
            user_id = payload.get("sub")
            request.user = User.objects.get(id=user_id)
            return True
        except (JWTError, User.DoesNotExist):
            return False