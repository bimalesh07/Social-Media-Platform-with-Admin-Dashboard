from django.db import models
import uuid
from django.conf import settings

class Post(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='posts'
    )
    content = models.TextField()
    image_url = models.URLField(blank=True, null=True)
    is_deleted = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


    class Meta:
        db_table = 'posts'
        ordering =['-created_at']

    def __str__(self):
        return f"{self.user.name}- {self.content[:50]}"
    

class Report(models.Model):
    REASON_CHOICES =(
        ('spam',        'Spam'),
        ('hate',        'Hate Speech'),
        ('violence',    'Violence'),
        ('harassment',  'Harassment'),
        ('other',       'Other'),
    )
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='reposts')
    reported_by =models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='report_posts'
    )
    reason = models.CharField(max_length=20, choices=REASON_CHOICES, default='other')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'reports'
        unique_together =('post','reported_by')
        ordering =['-created_at']

    def __str__(self):
        return f'{self.reported_by.name} reported {self.post.id}'