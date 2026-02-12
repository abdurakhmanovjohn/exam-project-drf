import random
from typing import Tuple

from django.contrib.auth import authenticate
from django.db import transaction

from rest_framework_simplejwt.tokens import RefreshToken

from .models import User, VerificationCode
from finance.models import (
        DEFAULT_EXPENSE_CATEGORIES,
        DEFAULT_INCOME_CATEGORIES,
        Category,
    )

def normalize_phone(phone: str) -> str:
    return phone.replace(" ", "").replace("-", "")


def generate_otp() -> str:
    return "".join(str(random.randint(0, 9)) for _ in range(6))


def create_and_send_otp(phone_number: str) -> None:
    phone_number = normalize_phone(phone_number)

    VerificationCode.objects.filter(
        phone_number=phone_number,
        is_used=False,
    ).delete()

    code = generate_otp()

    VerificationCode.objects.create(
        phone_number=phone_number,
        code=code,
    )

    print("=" * 40)
    print(f"OTP for {phone_number}: {code}")
    print("=" * 40)


def verify_otp(phone_number: str, code: str) -> bool:
    phone_number = normalize_phone(phone_number)

    otp = VerificationCode.objects.filter(
        phone_number=phone_number,
        code=code,
        is_used=False,
    ).first()

    if not otp:
        return False

    if otp.is_expired():
        return False

    otp.is_used = True
    otp.save(update_fields=["is_used"])

    return True

@transaction.atomic
def register_user(
    phone_number: str,
    first_name: str,
    last_name: str,
    password: str,
) -> User:
    phone_number = normalize_phone(phone_number)

    if User.objects.filter(phone_number=phone_number).exists():
        raise ValueError("User already exists")

    user = User.objects.create_user(
        phone_number=phone_number,
        first_name=first_name,
        last_name=last_name,
        password=password,
    )

    for name in DEFAULT_INCOME_CATEGORIES:
        Category.objects.create(
            user=user,
            name=name,
            type="income",
        )

    for name in DEFAULT_EXPENSE_CATEGORIES:
        Category.objects.create(
            user=user,
            name=name,
            type="expense",
        )

    return user


def login_user(phone_number: str, password: str) -> Tuple[str, str]:
    phone_number = normalize_phone(phone_number)

    user = authenticate(
        username=phone_number,
        password=password,
    )

    if not user:
        raise ValueError("Invalid credentials")

    refresh = RefreshToken.for_user(user)

    return (
        str(refresh),
        str(refresh.access_token),
    )