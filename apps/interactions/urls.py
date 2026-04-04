from django.urls import path
from apps.interactions import views

urlpatterns = [
    path('posts/<uuid:post_id>/like/',         views.LikeView.as_view(),           name='like_post'),
    path('posts/<uuid:post_id>/likes/',        views.PostLikesListview.as_view(),  name='post_likes'),
    path('posts/<uuid:post_id>/comments/',     views.CommentListCreateView.as_view(), name='comments'),
    path('comments/<uuid:comment_id>/',        views.CommentDetailView.as_view(),     name='comment_detail'),
]