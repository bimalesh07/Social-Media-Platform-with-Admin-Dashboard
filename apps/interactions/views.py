from django.shortcuts import render
from rest_framework import status, generics
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404

from apps.interactions.models import Like , Comment
from apps.interactions.serializers import (
    LikeSerializer,
    CommentSerializer,
    CommentWriteSerializer
)
from apps.posts.models import Post
from apps.users.permissions import IsNotBanned, IsOwnerOrAdmin



class LikeView(APIView):
    permission_classes = [IsAuthenticated, IsNotBanned]
    def post(self, request, post_id):
        post = get_object_or_404(Post, id=post_id, is_delete=False)

        like, created = Like.objects.get_or_create(
            user=request.user,
            post=post
        )

        if not created:
            return Response({
                'message':'You have already likes this post'
            }, status=status.HTTP_400_BAD_REQUEST)
        return Response(
            {'message':'Post liked successfully',
             'likes_count': post.likes.count()},
             status=status.HTTP_200_OK
        )
    
    def delete(self, request, post_id):
        post = get_object_or_404(Post, id=post_id, is_delete=False)
        like = Like.objects.filter(
            user=request.user,
            post = post
        ).first()

        if not like:
            return Response(
                {'message':'You have not liked this post'}
            )
        
        like.delete()
        return Response(
            {'message':'Post Unliked successfully',
              'likes_count': self.post.likes.count()
            },
            status=status.HTTP_200_OK)
    
class PostLikesListview(generics.ListAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = LikeSerializer()

    def get_queryset(self):
        post = get_object_or_404(Post, id=self.kwargs['post_id'], is_deleted=False)
        return Like.objects.filter(post=post)

class CommentListCreateView(APIView):
    permission_classes =[IsAuthenticated, IsNotBanned]
    def get(self, request, post_id):
        post = get_object_or_404(Post, id=post_id, is_deleted=False)
        comments = Comment.objects.filter(post =post)
        serializer = CommentSerializer(comments, many=True)
        return self.response(serializer.data)
    
    def post(self, request, post_id):
        post = get_object_or_404(Post, id=post_id, is_delete=False)
        serializer = CommentListCreateView(data=request)
        if serializer.is_valid():
            comment = serializer.save(user=request.user, post=post)
            return Response(
                CommentSerializer(comment).data,
                status=status.HTTP_201_CREATED
            )
        return Response(serializer.error, status=status.HTTP_400_BAD_REQUEST)

class CommentDetailView(APIView):
    permission_classes = [IsAuthenticated]

    def get_comment(self, comment_id):
        return get_object_or_404(Comment, id=comment_id)
    
    def put(self, request, comment_id):
        comment = self.get_comment(comment_id)

        if comment.user != request.user:
            return Response({'error':'You can only edit your own comments'}, status=status.HTTP_403_FORBIDDEN)
        
        serializer = CommentWriteSerializer(comment, data=request.data, partial=True)
        if serializer.is_valid():
            return Response(CommentSerializer(comment).data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def delete(self, request, comment_id):
        comment = self.get_comment(comment_id)

        if comment.user!= request.user and request.user.role!='admin':
            return Response({
                'error':' You Can only Delete Your own comments'
            }, status=status.HTTP_403_FORBIDDEN)
        
        comment.delete()

        return Response({
            'message':'Comment deleted successfully'

        },status=status.HTTP_200_OK)