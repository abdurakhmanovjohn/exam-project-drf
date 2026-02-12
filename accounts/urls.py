from django.urls import path
from .views import (
  RegisterPhoneAPIView,
  VerifyOTPAPIView,
  CompleteRegistrationAPIView,
  LoginAPIView,
)

urlpatterns = [
  path("register/phone/", RegisterPhoneAPIView.as_view()),
  path("register/verify/", VerifyOTPAPIView.as_view()),
  path("register/complete/", CompleteRegistrationAPIView.as_view()),
  path("login/", LoginAPIView.as_view()),
]