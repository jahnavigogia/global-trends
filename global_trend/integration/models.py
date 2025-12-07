from django.db import models

class CachedData(models.Model):
    key = models.CharField(max_length=100, unique=True)
    data = models.JSONField()
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.key