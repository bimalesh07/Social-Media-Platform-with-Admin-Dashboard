from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import get_user_model
from django.shortcuts import get_object_or_404
from apps.users.models import Follow
from apps.users.permissions import IsNotBanned
from rest_framework import status, generics

from apps.users.serializers import(
    RegisterSerializer,
    UserProfileSerializer,
    UpdateProfileSerializers,
    FollowSerializer,
    PublicUserSerializer
)


User = get_user_model()

class RegisterView(APIView):
    permission_classes = [AllowAny]
    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            refresh = RefreshToken.for_user(user)
            return Response({
                'message':'User Registered successfully',
                'user':UserProfileSerializer(user).data,
                'tokens':{
                    'access': str(refresh.access_token),
                    'refresh':str(refresh)
                }
            },status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
class LoginView((APIView)):
    permission_classes = [AllowAny]
    def post(self, request):
        email = request.data.get('email')
        password = request.data.get('password')

        if not email or not password:
            return Response({
                'error':'Email and password are required'
            },status=status.HTTP_400_BAD_REQUEST)
        
        try:
            user = User.objects.get(email=email)

        except User.DoesNotExist:
            return Response(
                {
                    'error':'Invalid Credentials'
                }, status=status.HTTP_401_UNAUTHORIZED
            )
        if not user.check_password(password):
            return Response({
                'error':' Invalid creadentials'
            }, status=status.HTTP_400_BAD_REQUEST)
        
        if user.is_banned:
            return self.response(
                {'error':'Your Account has been banned'},
                status=status.HTTP_403_FORBIDDEN

            )
        refresh = RefreshToken.for_user(user)
        return Response({
            'message':'Login SuccessFully',
            'user':UserProfileSerializer(user).data,
            'token':{
                'access':str(refresh.access_token),
                'refresh': str(refresh)
            }
        }, status=status.HTTP_200_OK)
        
class MyProfieView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        serializer =  UserProfileSerializer(request.user)
        return Response(serializer.data)
    
    def put(self, request):
        serializer = UpdateProfileSerializers(
            request.user, data=request.data, partial=True
        )
        if serializer.is_valid():
            serializer.save()

            return Response({
                'message':'Profile updated succesfully',
                'user':UserProfileSerializer(request.user).data
            })
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class PublicProfileView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, user_id):
        user = get_object_or_404(User, id = user_id)
        serializer = UserProfileSerializer(user)
        return Response(serializer.data)
    

class FollowView(APIView):
    permission_classes = [IsAuthenticated, IsNotBanned]
    def get(self, request, user_id):
        target_user = get_object_or_404(User, id=user_id)

        if target_user == request.user:
            return Response(
                {'error':'You Cannot follow yourself'},
                status=status.HTTP_400_BAD_REQUEST
            )
        follow, created = Follow.objects.get_or_create(
            follower = request.user,
            following=target_user
        )

        if not created:
            return Response(
                {'error':'You are already following this User'},
                status=status.HTTP_400_BAD_REQUEST
            )
        return Response(
            {'message':f" You are now following {target_user.name}"},
            status=status.HTTP_201_CREATED
        )
    
    def delete(self, request, user_id):
        # unfollow
        target_user = get_object_or_404(User, id=user_id)
        follow = Follow.objects.filter(
            follower = request.user,
            following = target_user
        ).first()

        if not follow:
            return Response({
                'error':'You are not Following this user'
            }, status=status.HTTP_400_BAD_REQUEST)
        
        follow.delete()
        return Response(
            {'message':f'You have a unfollowed {target_user.name}'}
        )


# Followers and Following Liat
class FollowingListView(generics.ListAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = PublicUserSerializer

    def get_queryset(self):
        user = get_object_or_404(User, id=self.kwargs['user_id'])
        # onley user who folling 
        follower_ids = Follow.objects.filter(
            following=user
        ).values_list('follower_id', flat=True)

        return User.objects.filter(id__in=follower_ids)

class FollowingListView(generics.ListAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = PublicUserSerializer

    def get_queryset(self):
        user = get_object_or_404(User, id=self.kwargs['user_id'])
        #  user following 
        following_ids = Follow.objects.filter(
            follower = user
        ).values_list('following_id',  flat=True)

        return User.objects.filter(id__in=following_ids)
