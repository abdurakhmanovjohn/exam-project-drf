from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny

from rest_framework_simplejwt.tokens import RefreshToken

from .serializers import (
  PhoneRegistrationSerializer,
  OTPVerificationSerializer,
  CompleteRegistrationSerializer,
  LoginSerializer,
)

class RegisterPhoneAPIView(APIView):
  permission_classes = [AllowAny]

  def post(self, request):
    serializer = PhoneRegistrationSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    serializer.save()
    return Response(
      {"detail": "OTP sent"},
      status=status.HTTP_200_OK
    )
  

class VerifyOTPAPIView(APIView):
  permission_classes = [AllowAny]

  def post(self, request):
    serializer = OTPVerificationSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    return Response(
      {"detail": "Phone verified"},
      status=status.HTTP_200_OK
    )


class CompleteRegistrationAPIView(APIView):
  permission_classes = [AllowAny]

  def post(self, request):
    serializer = CompleteRegistrationSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    user = serializer.save()

    refresh = RefreshToken.for_user(user)

    return Response({
      "refresh": str(refresh),
      "access": str(refresh.access_token),
    })

class LoginAPIView(APIView):
  permission_classes = [AllowAny]

  def post(self, request):
    serializer = LoginSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)

    user = serializer.validated_data["user"]
    refresh = RefreshToken.for_user(user)

    return Response({
      "refresh": str(refresh),
      "access": str(refresh.access_token),
    })