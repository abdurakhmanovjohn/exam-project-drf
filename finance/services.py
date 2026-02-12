from decimal import Decimal
from django.db import transaction

from core.services.currency import convert_amount


@transaction.atomic
def apply_income(wallet, amount: Decimal, currency: str):
    converted = convert_amount(amount, currency, wallet.currency)

    wallet.balance += converted
    wallet.save(update_fields=["balance"])


@transaction.atomic
def apply_expense(wallet, amount: Decimal, currency: str):
    converted = convert_amount(amount, currency, wallet.currency)

    if wallet.balance < converted:
        raise ValueError("Insufficient balance")

    wallet.balance -= converted
    wallet.save(update_fields=["balance"])