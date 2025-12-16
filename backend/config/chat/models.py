from django.db import models
from django.contrib.auth.models import User
from django.conf import settings
from cryptography.fernet import Fernet

class ChatRoom(models.Model):
    name = models.CharField(max_length=255)
    members = models.ManyToManyField(User, related_name='chat_rooms')
    is_group = models.BooleanField(default=False)

    def __str__(self):
        return self.name

class ChatMessage(models.Model):
    room = models.ForeignKey(ChatRoom, on_delete=models.CASCADE, related_name='messages')
    sender = models.ForeignKey(User, on_delete=models.CASCADE)
    # Store encrypted content
    encrypted_content = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)

    def set_content(self, content):
        f = Fernet(settings.ENCRYPTION_KEY.encode())
        self.encrypted_content = f.encrypt(content.encode()).decode()

    def get_content(self):
        f = Fernet(settings.ENCRYPTION_KEY.encode())
        return f.decrypt(self.encrypted_content.encode()).decode()

    def __str__(self):
        return f"Message from {self.sender.username} in {self.room.name}"
