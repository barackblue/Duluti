from django.contrib import admin
from .models import *
from django.utils.html import format_html




# Profile admin
@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'avatar_tag', 'bio', 'github', 'twitter', 'linkedin', 'instagram')
    search_fields = ('user__username',)
    
    def avatar_tag(self, obj):
        if obj.avatar:
            return format_html('<img src="{}" style="width:50px; height:50px; object-fit: cover; border-radius:50%;" />', obj.avatar.url)
        return "-"
    avatar_tag.short_description = 'Avatar'



# Change Django admin site header and title
admin.site.site_header = "Duluti Node Admin Portal"
admin.site.site_title = "Duluti Node"
admin.site.index_title = "Welcome to Duluti Node Dashboard"