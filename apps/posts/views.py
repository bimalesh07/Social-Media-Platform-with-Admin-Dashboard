from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework import status , generics
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from django.contrib.auth import get_user_model

from apps.posts.models import Post, Report

from apps.users.models import Follow
from apps.users.permissions import IsOwnerOrAdmin, IsNotBanned

from apps.posts.serializers import(
    PostSerializers,
    CreatePostSerializer,
    UpdatePostSerializer,
    ReportSerializer
)

User = get_user_model()

class CreatePostView(APIView):
    permission_classes = [IsAuthenticated, IsNotBanned]

    def post(self, request):
        serializer = CreatePostSerializer(data=request.data)
        if serializer.is_valid():
            post = serializer.save(user=request.user)
            return Response(PostSerializers(post).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
class PostDetailsView(APIView):
    permission_classes = [IsAuthenticated]
    def get_post(self, post_id):
        return get_object_or_404(Post, id=post_id, is_deleted=False)
    
    def get(self, request, post_id):
        post = self.get_post(post_id)
        return Response(PostSerializers(post).data)
    
    def put(self, request, post_id):
        post = self.get_post(post_id)
        if post.user!= request.user:
            return Response(
                {'error:'' You can only edit your own posts'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        seralizer = UpdatePostSerializer(post, data= request.data, partial=True)
        if seralizer.is_valid():
            seralizer.save()
            return Response(PostSerializers(post).data)
        return Response(seralizer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def delete(self, request, post_id):
        post = self.get_post(post_id)

        if post.user != request.user and request.user.role!='admin':
            return Response(
                {'error':'You Can onely delete you own post'},
                status=status.HTTP_403_FORBIDDEN
            )
        post.is_deleted=True 
        post.save()
        return Response({
            'message':'Post deleted successfully'
        }, status=status.HTTP_200_OK)
    
class MypostView(generics.ListAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = PostSerializers

    def get_queryset(self):
        return Post.objects.filter(user=self.request.user, is_delete=False)
    

class UserPostView(generics.ListAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = PostSerializers

    def get_queryset(self):
        user = get_object_or_404(User, id=self.kwargs['user_id'])
        return Post.objects.filter(user=user, is_delete=False)


class FeedView(generics.ListAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = PostSerializers
    def get_queryset(self):
        # follow their psot 
        following_ids = Follow.objects.filter(follower = self.request.user).values_list('following_id', falt=True)
        return Post.objects.filter(user_id__in=following_ids, is_deleted=False)


class ReportPostView(APIView):
    permission_classes = [IsAuthenticated,IsNotBanned]
    def post (self, request, post_id):
        post = get_object_or_404(Post, id=post_id, is_deleted=False)

        if post.user == request.user:
            return Response({
                'error':'You Cannot report your own post'
            }, status=status.HTTP_400_BAD_REQUEST)
        serializer = ReportSerializer(data= request.data)
        if serializer.is_valid():
            
            report, created = Report.objects.get_or_create(
                post=post,
                reported_by = request.user,
                defaults={'reason': serializer.validated_data.get('reason','other')}
            )
            if not created:
                return Response(
                    {'error':'You have already reported this post'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            return Response(
                {'message':'Post reported successfully'},
                status=status.HTTP_201_CREATED
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
            