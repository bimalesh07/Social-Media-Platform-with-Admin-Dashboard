from django.urls import path
from apps.admin_dashboard import views

urlpatterns = [

    path('admin/stats/',views.StatusView.as_view(), name='admin_stats'),
    path('admin/daily-activity/',  views.DailyActivityView.as_view(),  name='daily_activity'),

    path('admin/users/',views.AdminUserListView.as_view(), name='admin_users'),
    path('admin/users/<uuid:user_id>/ban/', views.AdminBanUserView.as_view(), name='admin_ban_user'),

    path('admin/posts/', views.AdminPostListView.as_view(),name='admin_posts'),
    path('admin/posts/<uuid:post_id>/delete/', views.AdminDeletePostView.as_view(), name='admin_delete_post'),

    path('admin/reports/',views.AdminRepostListView.as_view(), name='admin_reports'),
]