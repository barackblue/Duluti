

# Register your models here.
from django.contrib import admin
from .models import Memory

@admin.register(Memory)
class MemoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'owner', 'caption', 'is_public', 'created_at')
    list_filter = ('is_public', 'created_at', 'owner')
    search_fields = ('caption', 'owner__username')
    ordering = ('-created_at',)
    readonly_fields = ('created_at',)