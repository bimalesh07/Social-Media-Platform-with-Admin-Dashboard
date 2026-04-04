from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView
from apps.users import views

urlpatterns=[
    # auth
    path('auth/register/', views.RegisterView.as_view(), name='register'),
    path('auth/login/', views.LoginView.as_view(), name='login'),
    path('auth/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # profiel 

    path('user/me/', views.MyProfieView.as_view(), name='my_profile'),
    path('user/<uuid:user_id>/', views.PublicProfileView.as_view(), name='public_profile'),

    # Follow

    path('users/<uuid:user_id>/follow/', views.FollowView.as_view(), name='follow'),
    path('users/<uuid:user_id>/followers/',  views.FollowingListView.as_view(),  name='followers'),
    path('users/<uuid:user_id>/following/',  views.FollowingListView.as_view(),  name='following')



]