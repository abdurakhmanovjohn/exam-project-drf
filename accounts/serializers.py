from django.contrib.auth import authenticate
from django.utils.translation import gettext_lazy as _
from rest_framework import serializers

from .models import User
from .services import create_and_send_otp, verify_otp
from finance.models import (
            DEFAULT_EXPENSE_CATEGORIES,
            DEFAULT_INCOME_CATEGORIES,
            Category,
        )


class PhoneRegistrationSerializer(serializers.Serializer):
    phone_number = serializers.CharField(max_length=20)

    def validate_phone_number(self, value):
        if User.objects.filter(phone_number=value).exists():
            raise serializers.ValidationError(_("Phone already registered"))
        return value

    def create(self, validated_data):
        phone = validated_data["phone_number"]
        create_and_send_otp(phone)
        return {"phone_number": phone}


class OTPVerificationSerializer(serializers.Serializer):
    phone_number = serializers.CharField(max_length=20)
    code = serializers.CharField(max_length=6)

    def validate(self, attrs):
        if not verify_otp(attrs["phone_number"], attrs["code"]):
            raise serializers.ValidationError(_("Invalid or expired code"))
        return attrs


class CompleteRegistrationSerializer(serializers.ModelSerializer):
    password1 = serializers.CharField(write_only=True)
    password2 = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ("phone_number", "first_name", "last_name", "password1", "password2")

    def validate(self, attrs):
        if attrs["password1"] != attrs["password2"]:
            raise serializers.ValidationError(_("Passwords do not match"))
        return attrs

    def create(self, validated_data):
        validated_data.pop("password2")
        password = validated_data.pop("password1")

        user = User.objects.create_user(
            phone_number=validated_data["phone_number"],
            first_name=validated_data["first_name"],
            password=password,
            last_name=validated_data.get("last_name", ""),
        )

        for name in DEFAULT_INCOME_CATEGORIES:
            Category.objects.create(user=user, name=name, type="income")

        for name in DEFAULT_EXPENSE_CATEGORIES:
            Category.objects.create(user=user, name=name, type="expense")

        return user


class LoginSerializer(serializers.Serializer):
    phone_number = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, attrs):
        user = authenticate(
            username=attrs["phone_number"],
            password=attrs["password"],
        )

        if not user:
            raise serializers.ValidationError(_("Invalid credentials"))

        attrs["user"] = user
        return attrs
