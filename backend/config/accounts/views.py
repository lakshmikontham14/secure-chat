from django.contrib.auth import authenticate
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import RefreshToken
from .auth_utils import create_access_token, generate_refresh_token
from django.utils import timezone
from datetime import timedelta
import hashlib

@api_view(["POST"])
def login(request):
    username = request.data.get("username")
    password = request.data.get("password")

    user = authenticate(username=username, password=password)

    if not user:
        return Response(
            {"error": "Invalid credentials"},
            status=status.HTTP_401_UNAUTHORIZED
        )

    access = create_access_token(user.id)
    refresh, hashed = generate_refresh_token()

    RefreshToken.objects.create(
        user=user,
        token_hash=hashed,
        expires_at=timezone.now() + timedelta(days=7)
    )

    return Response({
        "access": access,
        "refresh": refresh
    })

@api_view(["POST"])
def refresh_token(request):
    refresh = request.data.get("refresh")
    if not refresh:
        return Response({"error": "Refresh token not provided"}, status=status.HTTP_400_BAD_REQUEST)

    hashed_refresh = hashlib.sha256(refresh.encode()).hexdigest()

    try:
        token = RefreshToken.objects.get(token_hash=hashed_refresh)

        if token.expires_at < timezone.now():
            token.delete()
            return Response({"error": "Refresh token expired"}, status=status.HTTP_401_UNAUTHORIZED)

        # Optional: Implement token rotation by deleting the old token
        # and issuing a new refresh token here.

        access = create_access_token(token.user.id)
        return Response({"access": access})

    except RefreshToken.DoesNotExist:
        return Response({"error": "Invalid refresh token"}, status=status.HTTP_401_UNAUTHORIZED)
