from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import PermissionDenied
from .models import ChatRoom, ChatMessage
from .serializers import ChatRoomSerializer, ChatMessageSerializer


class ChatRoomListView(generics.ListAPIView):
    """
    API view to list all chat rooms for the authenticated user.
    """
    serializer_class = ChatRoomSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        # Return rooms where the current user is a member
        return self.request.user.chat_rooms.all()


class ChatMessageListView(generics.ListAPIView):
    """
    API view to list all messages in a specific chat room.
    """
    serializer_class = ChatMessageSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        room_id = self.kwargs['room_id']
        if not self.request.user.chat_rooms.filter(id=room_id).exists():
            raise PermissionDenied("You are not a member of this chat room.")
        return ChatMessage.objects.filter(room_id=room_id).order_by('timestamp')