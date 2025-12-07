from django.contrib import admin
from .models import CachedData

@admin.register(CachedData)
class CachedDataAdmin(admin.ModelAdmin):
    list_display = ('key', 'updated_at')
