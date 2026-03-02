import uuid
import os
from django.db import models
from django.contrib.auth.models import User

def memory_image_path(instance, filename):
    ext = filename.split('.')[-1]
    return os.path.join('memories', f"{uuid.uuid4()}.{ext}")  # stored under MEDIA_ROOT/memories/

class Memory(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='memories')
    image = models.ImageField(upload_to=memory_image_path)
    caption = models.CharField(max_length=255, blank=True)
    is_public = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)