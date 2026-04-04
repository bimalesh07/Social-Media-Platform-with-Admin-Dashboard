from rest_framework import status, generics
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.contrib.auth import get_user_model
from django.db.models import Count
from django.db.models.functions import TruncDate

from apps.posts.models import Post, Report
from apps.interactions.models import Like, Comment
from apps.users.permissions import IsAdmin
from apps.admin_dashboard.serializers import (
    StatsSerializer,
    DailyActivitySerializer,
    AdminUserSerializer,
    AdminPostSerializer,
    AdminReportSerializer,
)

User = get_user_model()

class StatusView(APIView):
    permission_classes = [IsAuthenticated, IsAdmin]
    def get(self, request):
        stats = {
            'total_users'   : User.objects.count(),
            'total_posts'   : Post.objects.filter(is_deleted=False).count(),
            'total_likes'   : Like.objects.count(),
            'total_comments': Comment.objects.count(),
            'banned_users'  : User.objects.filter(is_banned=True).count(),
            'deleted_posts' : Post.objects.filter(is_deleted=True).count(),
        }
        serializer = StatsSerializer(stats)
        return Response(serializer.data)
        
class DailyActivityView(APIView):
    permission_classes = [IsAuthenticated, IsAdmin]
    def get(self, request):
        activity =(
            Post.objects.filter(is_deleted=False)
            .annotate(data=TruncDate('created_at'))
            .values('data')
            .annotate(post_count=Count('id'))
            .order_by('-date')[:7]
        )
        serializer = DailyActivitySerializer(activity, many=True)
        return Response(serializer.data)
    

class AdminUserListView(generics.ListAPIView):
    permission_classes = [IsAuthenticated, IsAdmin]
    serializer_class = AdminUserSerializer
    def get_queryset(self):
        queryset = User.objects.all()

        is_banned = self.request.query_params.get('is_banned')

        if is_banned is not None:
            queryset = queryset.filter(is_banned=is_banned.lower()=='true')

        search = self.request.query_params.get('search')
        if search:
            queryset = queryset.filter(name__icontains=search) | \
                       queryset.filter(email__icontains=search)
        return queryset
    

class AdminBanUserView(APIView):
    permission_classes = [IsAuthenticated, IsAdmin]

    def post(self, request, user_id):
        user = User.objects.filter(id=user_id).first()
        if not user:
            return Response(
                {'error':'User Not Found'},
                status=status.HTTP_404_NOT_FOUND
            )
        if user.role =='admin':
            return Response({
                'error':'Cannot Ban an admin user'
            },status=status.HTTP_400_BAD_REQUEST)
        
        if user.is_banned:
            return Response({'errror':'User is already banned'}, status=status.HTTP_400_BAD_REQUEST
        )

        user.is_banned = True
        user.save()
        return Response({
            'message':f'{user.name} has been banned'
        }, status=status.HTTP_200_OK)
        
    def delete(self, request, user_id):
        user = User.objects.filter(id=user_id).first()
        if not user:
            return Response({'error':'User is Not banned'},
                            status=status.HTTP_400_BAD_REQUEST)
        user.is_banned= False
        user.save()
        return Response({'message': f'{user.name} has been unbanned'},
                        status=status.HTTP_200_OK)
    

class AdminPostListView(generics.ListAPIView):
    permission_classes = [IsAuthenticated, IsAdmin]
    serializer_class = AdminPostSerializer

    def get_queryset(self):
        queryset = Post.objects.all()
        
        # filter by deleted
        is_deleted = self.request.query_params.get('is_deleted')
        if is_deleted is not None:
            queryset = queryset.filter(is_deleted=is_deleted.lower()=='true')
            return queryset


class AdminDeletePostView(APIView):
    permission_classes = [IsAuthenticated, IsAdmin]

    def delete(self, request, post_id):
        post = Post.objects.filter(id=post_id).first()
        if not post:
            return Response({'error':'Post not found'},
             status=status.HTTP_404_NOT_FOUND
            )
        if post.is_deleted:
            return Response({'error':'Post is already deleted'},
                            status=status.HTTP_400_BAD_REQUEST
                            )
        post.is_deleted= True
        post.save()
        return Response(
            {
                'error':'Post hasbeen deleted'
            }, status=status.HTTP_200_OK
        )
    
class AdminRepostListView(generics.ListAPIView):
    permission_classes = [IsAuthenticated, IsAdmin]
    serializer_class = AdminReportSerializer

    def get_queryset(self):
        queryset = Report.objects.select_related('post','reported_by').all()
        # filter by reson
        reason = self.request.query_params.get('reason')
        if reason:
            queryset = queryset.filter(reason=reason)

        return queryset

        
        





