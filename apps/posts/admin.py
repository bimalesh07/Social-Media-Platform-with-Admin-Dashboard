from django.contrib import admin
from apps.posts.models import Post, Report

@admin.register(Post)
class Postadmin(admin.ModelAdmin):
    list_display =['id','user','content','is_deleted', 'created_at']
    list_filter = ['is_deleted']
    search_fields =['user_name','content']

@admin.register(Report)
class ReportAdmin(admin.ModelAdmin):
    list_display=['id','post','reported_by','reason','created_at']
    list_filter =['reason']
    search_fields=['reported_by__name']