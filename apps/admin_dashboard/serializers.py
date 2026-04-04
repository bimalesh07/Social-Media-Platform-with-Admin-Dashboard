from rest_framework import serializers
from django.contrib.auth import get_user_model
from apps.posts.models import Post, Report
from apps.interactions.models import Like, Comment

User = get_user_model()

class StatsSerializer(serializers.Serializer):
    total_users    = serializers.IntegerField()
    total_posts    = serializers.IntegerField()
    total_likes    = serializers.IntegerField()
    total_comments = serializers.IntegerField()
    banned_users   = serializers.IntegerField()
    deleted_posts  = serializers.IntegerField()

class DailyActivitySerializer(serializers.Serializer):
    data = serializers.DateField()
    post_count = serializers.IntegerField()


class AdminUserSerializer(serializers.ModelSerializer):
    posts_count = serializers.SerializerMethodField()

    class Meta:
        model  = User
        fields = [
            'id', 'name', 'email', 'role',
            'is_banned', 'posts_count', 'created_at'
        ]

    def get_posts_count(self, obj):
        return obj.posts.filter(is_deleted=False).count()


class AdminPostSerializer(serializers.ModelSerializer):
    user_name = serializers.CharField(source='user.name', read_only=True)
    likes_count  = serializers.SerializerMethodField()
    comments_count = serializers.SerializerMethodField()
    reports_count  = serializers.SerializerMethodField()

    class Meta:
        model  = Post
        fields = [
            'id', 'user_name', 'content', 'image_url',
            'is_deleted', 'likes_count', 'comments_count',
            'reports_count', 'created_at'
        ]

    def get_likes_count(self, obj):
        return obj.likes.count()

    def get_comments_count(self, obj):
        return obj.comments.count()

    def get_reports_count(self, obj):
        return obj.reports.count()
    

class AdminReportSerializer(serializers.ModelSerializer):
    reported_by_name = serializers.CharField(source='reported_by.name', read_only=True)
    post_content  = serializers.CharField(source='post.content',     read_only=True)

    class Meta:
        model  = Report
        fields = [
            'id', 'post', 'post_content',
            'reported_by', 'reported_by_name',
            'reason', 'created_at'
        ]