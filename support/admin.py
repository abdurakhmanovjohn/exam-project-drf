from django.contrib import admin
from django.utils.translation import gettext_lazy as _

from .models import Conversation, Message

class MessageInline(admin.TabularInline):
    model = Message
    extra = 1
    readonly_fields = (
        "sender",
        "created_at",
        "is_admin",
    )
    fields = (
        "sender",
        "text",
        "is_admin",
        "created_at",
    )

    def has_delete_permission(self, request, obj=None):
        return False

@admin.register(Conversation)
class ConversationAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "user",
        "updated_at",
        "created_at",
    )
    search_fields = (
        "user__phone_number",
        "user__first_name",
        "user__last_name",
    )
    ordering = ("-updated_at",)
    readonly_fields = (
        "created_at",
        "updated_at",
    )
    inlines = [MessageInline]

    fieldsets = (
        (_("Conversation Info"), {
            "fields": (
                "user",
                "created_at",
                "updated_at",
            )
        }),
    )

    def save_formset(self, request, form, formset, change):
        instances = formset.save(commit=False)

        for instance in instances:
            if not instance.pk:
                instance.sender = request.user
                instance.is_admin = True
            instance.save()

        formset.save_m2m()

@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "conversation",
        "sender",
        "is_admin",
        "created_at",
    )
    list_filter = (
        "is_admin",
        "created_at",
    )
    search_fields = (
        "conversation__user__phone_number",
        "sender__phone_number",
    )
    ordering = ("created_at",)
    readonly_fields = (
        "created_at",
    )