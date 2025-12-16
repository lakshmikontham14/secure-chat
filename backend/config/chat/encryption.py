from cryptography.fernet import Fernet
from django.conf import settings

cipher = Fernet(settings.ENCRYPTION_KEY.encode())

def encrypt(text):
    return cipher.encrypt(text.encode())

def decrypt(data):
    return cipher.decrypt(data).decode()
