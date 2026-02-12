from rest_framework import serializers
from .models import Conversation, Message


class MessageSerializer(serializers.ModelSerializer):
    sender_name = serializers.SerializerMethodField()

    class Meta:
        model = Message
        fields = (
            "id",
            "text",
            "is_admin",
            "created_at",
            "sender_name",
        )
        read_only_fields = (
            "is_admin",
            "created_at",
            "sender_name",
        )

    def get_sender_name(self, obj):
        return obj.sender.get_full_name() or obj.sender.phone_number
    

class ConversationSerializer(serializers.ModelSerializer):
    messages = MessageSerializer(many=True, read_only=True)
    user_phone = serializers.CharField(source="user.phone_number", read_only=True)

    class Meta:
        model = Conversation
        fields = (
            "id",
            "user_phone",
            "created_at",
            "updated_at",
            "messages",
        )