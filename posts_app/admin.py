from django.contrib import admin
from django.contrib.auth import get_user_model
from .models import Post

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):

    list_display = ('title', 'author', 'created_at', 'has_media')
    list_filter = ('created_at', 'author')
    search_fields = ('title', 'content', 'author__username')

    def has_media(self, obj):
        return bool(obj.image_url or obj.video_url)
    has_media.boolean = True
    has_media.short_description = 'Média'
