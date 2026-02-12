from django.contrib import admin
from django.utils.translation import gettext_lazy as _

from .models import Wallet, Transfer


@admin.register(Wallet)
class WalletAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "name",
        "currency",
        "balance",
        "user",
        "created_at",
    )
    list_filter = ("currency", "created_at")
    search_fields = (
        "name",
        "user__phone_number",
        "user__first_name",
        "user__last_name",
    )
    ordering = ("-created_at",)
    readonly_fields = ("created_at",)

    fieldsets = (
        (_("Basic Info"), {
            "fields": (
                "user",
                "name",
                "currency",
                "balance",
            )
        }),
        (_("Metadata"), {
            "fields": ("created_at",)
        }),
    )


@admin.register(Transfer)
class TransferAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "user",
        "from_wallet",
        "to_wallet",
        "amount_from",
        "amount_to",
        "exchange_rate",
        "date",
        "created_at",
    )
    list_filter = (
        "date",
        "created_at",
        "from_wallet__currency",
    )
    search_fields = (
        "user__phone_number",
        "from_wallet__name",
        "to_wallet__name",
    )
    ordering = ("-date", "-created_at")
    readonly_fields = (
        "created_at",
        "exchange_rate",
        "amount_to",
    )

    fieldsets = (
        (_("Transfer Details"), {
            "fields": (
                "user",
                "from_wallet",
                "to_wallet",
                "amount_from",
                "amount_to",
                "exchange_rate",
                "date",
            )
        }),
        (_("Metadata"), {
            "fields": ("created_at",)
        }),
    )