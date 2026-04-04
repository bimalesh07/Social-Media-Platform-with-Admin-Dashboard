from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from apps.users.models import User, Follow


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display   = ['email', 'name', 'role', 'is_banned', 'created_at']
    list_filter    = ['role', 'is_banned']
    search_fields  = ['email', 'name']
    ordering       = ['-created_at']
    fieldsets      = (
        (None,          {'fields': ('email', 'password')}),
        ('Personal',    {'fields': ('name', 'avatar_url')}),
        ('Permissions', {'fields': ('role', 'is_banned', 'is_active', 'is_staff', 'is_superuser')}),
    )
    add_fieldsets  = (
        (None, {
            'classes': ('wide',),
            'fields' : ('email', 'name', 'password1', 'password2', 'role'),
        }),
    )


@admin.register(Follow)
class FollowAdmin(admin.ModelAdmin):
    list_display  = ['follower', 'following', 'created_at']
    search_fields = ['follower__name', 'following__name']