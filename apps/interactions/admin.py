from django.contrib import admin
from apps.interactions.models import Like, Comment


@admin.register(Like)
class LikeAdmin(admin.ModelAdmin):
    list_display  = ['user', 'post', 'created_at']
    search_fields = ['user__name']


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display  = ['user', 'post', 'content', 'created_at']
    search_fields = ['user__name', 'content']