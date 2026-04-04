from rest_framework import serializers
from django.contrib.auth import get_user_model
from apps.users.models import Follow

User = get_user_model()


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only = True, min_length=6)
    password2 = serializers.CharField(write_only = True, label= 'Confirm Password')
    class Meta:
        model =User
        fields = ['id', 'name', 'email', 'password', 'password2', 'avatar_url', 'role']
        read_only_fields = ['id']
    
    def validate(self, attrs):
        if attrs['password']!= attrs['password2']:
            raise serializers.ValidationError({'password':'Passwords do not match'})
        return attrs
    
    def create(self, validated_data):
        validated_data.pop('password2')
        user = User.objects.create_user(**validated_data)
        return user
    

class UserProfileSerializer(serializers.ModelSerializer):
    followers_count = serializers.SerializerMethodField()
    following_count = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = [
            'id', 'name', 'email', 'avatar_url',
            'role', 'is_banned', 'created_at',
            'followers_count', 'following_count'
        ]
        read_only_fields = ['id', 'email', 'role', 'is_banned', 'created_at']

    def get_followers_count(self, obj):
        return obj.followers_set.count()
    
    def get_following_count(self, obj):
        return obj.following_set.count()
    
class UpdateProfileSerializers(serializers.ModelSerializer):
    class Meta:
        model =User
        fields=['name','avtar_url']

class FollowSerializer(serializers.ModelSerializer):
    follower_name = serializers.CharField(source='follower.name', read_only=True)
    following_name = serializers.CharField(source='following.name', read_only=True)

    class Meta:
        model  = Follow
        fields = ['id', 'follower', 'follower_name', 'following', 'following_name', 'created_at']
        read_only_fields = ['id', 'follower', 'created_at']
        

class PublicUserSerializer(serializers.ModelSerializer):
    class Meta:
        model  = User
        fields = ['id', 'name', 'avatar_url', 'created_at']
