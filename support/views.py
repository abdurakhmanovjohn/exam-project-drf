from rest_framework.viewsets import ViewSet, ModelViewSet
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import action
from django.shortcuts import get_object_or_404

from .models import Conversation, Message
from .serializers import ConversationSerializer, MessageSerializer
from .permissions import IsAdminUserCustom

class UserConversationAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        conversation, _ = Conversation.objects.get_or_create(
            user=request.user
        )

        serializer = ConversationSerializer(conversation)
        return Response(serializer.data)

    def post(self, request):
        conversation, _ = Conversation.objects.get_or_create(
            user=request.user
        )

        serializer = MessageSerializer(data=request.data)

        if serializer.is_valid():
            Message.objects.create(
                conversation=conversation,
                sender=request.user,
                text=serializer.validated_data["text"],
                is_admin=False,
            )
            return Response({"detail": "Message sent"})

        return Response(serializer.errors, status=400)


class AdminConversationViewSet(ModelViewSet):
    permission_classes = [IsAuthenticated, IsAdminUserCustom]
    serializer_class = ConversationSerializer
    queryset = Conversation.objects.select_related("user").prefetch_related("messages")

    @action(detail=True, methods=["post"])
    def reply(self, request, pk=None):
        conversation = self.get_object()

        text = request.data.get("text")
        if not text:
            return Response({"detail": "Text is required"}, status=400)

        Message.objects.create(
            conversation=conversation,
            sender=request.user,
            text=text,
            is_admin=True,
        )

        return Response({"detail": "Reply sent"})