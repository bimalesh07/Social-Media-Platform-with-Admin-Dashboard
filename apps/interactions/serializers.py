from rest_framework import serializers
from apps.interactions.models import Like, Comment
from django.contrib.auth import get_user_model

User = get_user_model()

class CommentAuthorSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields =['id','name','avatar_url']

class LikeSerializer(serializers.ModelSerializer):
    user_name = serializers.CharField(source='user.name', read_only= True)
    class Meta:
        model = Like
        fields =['id','user','user_name','post','created_at']
        read_only_fields =['id','user','user_name','post','created_at']

class CommentSerializer(serializers.ModelSerializer):
    user = CommentAuthorSerializer(read_only=True)
    class Meta:
        model = Comment
        fields =['id','user','post','created_at','updated_at']
        read_only_fields =['id','user','post','created_at','updated_at']
    
    def validate_content(self, value):
        if len(value.strip()) ==0:
            raise serializers.ValidationError('Comments cannot be empty')
        return value

class CommentWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields =['content']
    def validate_content(self, value):
        if len(value.strip())==0:
            raise serializers.ValidationError('Comment cannot be Empty')
        return value

