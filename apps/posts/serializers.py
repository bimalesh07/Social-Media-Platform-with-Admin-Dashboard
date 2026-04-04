from rest_framework import serializers
from apps.posts.models import Post,Report
from django.contrib.auth import get_user_model

User = get_user_model()

# POST Author Details
class PostAuthorSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields =['id','name','avtar_url']

class PostSerializers(serializers.ModelSerializer):
    user = PostAuthorSerializer(read_only =True)
    likes_count = serializers.SerializerMethodField()
    comments_count = serializers.SerializerMethodField()
    class Meta:
        model = Post
        fields = [
            'id','user','content','image_url','likes_count','comments_count',
            'created_at','updated_at'
        ]
        read_only_fields =['id','user','created_at','updated_at']

    def get_likes_count(self, obj):
       return obj.likes.count()

    def get_comments_count(self, obj):
       return obj.comments.count()

class CreatePostSerializer(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = ['id','content','image_url']
        read_only_fields =['id']

    def validate_content(self, value):
        if len(value.strip()) ==0:
            raise serializers.ValidationError('Content connot be empty')
        return value
    

class UpdatePostSerializer(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = ['content', 'images_ulr']
    
    def validate_content(self, value):
        if len(value.strip()) ==0:
            raise serializers.ValidationError('Content Cannot be empty')
        return value
    
class ReportSerializer(serializers.ModelSerializer):
    class Meta:
        model = Report
        fields =['id','post','reported_by','reason','created_at',]
        read_only_fields =['id','post','reported_by','created_at']