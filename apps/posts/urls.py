from django.urls import path
from apps.posts import views

urlpatterns = [
    path('posts/',views.CreatePostView.as_view(),name='create_post'),
    path('posts/<uuid:post_id>/', views.PostDetailsView.as_view(),  name='post_detail'),

    path('posts/me/',views.MypostView.as_view(), name='my_posts'),
    path('posts/user/<uuid:user_id>/', views.UserPostView.as_view(), name='user_posts'),

    path('posts/feed/',views.FeedView.as_view(), name='feed'),
    path('posts/<uuid:post_id>/report/', views.ReportPostView.as_view(), name='report_post'),
    
]