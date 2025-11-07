

# Create your models here.
from django.db import models

class ReceivedEvent(models.Model):
    event_id = models.CharField(max_length=200, unique=True)
    provider = models.CharField(max_length=50)
    payload = models.JSONField()
    created_at = models.DateTimeField(auto_now_add=True)
