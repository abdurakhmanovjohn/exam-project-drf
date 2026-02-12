from django.contrib import admin
from django.utils.translation import gettext_lazy as _

from .models import Category, Income, Expense


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "name",
        "type",
        "user",
        "created_at",
    )
    list_filter = ("type", "created_at")
    search_fields = (
        "name",
        "user__phone_number",
    )
    ordering = ("name",)
    readonly_fields = ("created_at",)

    fieldsets = (
        (_("Category Info"), {
            "fields": (
                "user",
                "name",
                "type",
            )
        }),
        (_("Metadata"), {
            "fields": ("created_at",)
        }),
    )


@admin.register(Income)
class IncomeAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "user",
        "wallet",
        "category",
        "amount",
        "currency",
        "date",
        "created_at",
    )
    list_filter = (
        "currency",
        "date",
        "created_at",
    )
    search_fields = (
        "user__phone_number",
        "wallet__name",
        "category__name",
    )
    ordering = ("-date", "-created_at")
    readonly_fields = ("created_at",)

    fieldsets = (
        (_("Income Details"), {
            "fields": (
                "user",
                "wallet",
                "category",
                "amount",
                "currency",
                "date",
            )
        }),
        (_("Metadata"), {
            "fields": ("created_at",)
        }),
    )


@admin.register(Expense)
class ExpenseAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "user",
        "wallet",
        "category",
        "amount",
        "currency",
        "date",
        "created_at",
    )
    list_filter = (
        "currency",
        "date",
        "created_at",
    )
    search_fields = (
        "user__phone_number",
        "wallet__name",
        "category__name",
    )
    ordering = ("-date", "-created_at")
    readonly_fields = ("created_at",)

    fieldsets = (
        (_("Expense Details"), {
            "fields": (
                "user",
                "wallet",
                "category",
                "amount",
                "currency",
                "date",
            )
        }),
        (_("Metadata"), {
            "fields": ("created_at",)
        }),
    )