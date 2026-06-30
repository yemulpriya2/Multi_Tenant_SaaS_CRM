from django.db import models
from accounts.models import User

class AuditLog(models.Model):
    ACTIONS=[
        ('CREATE','Create'),
        ('UPDATE','Update'),
        ('DELETE','Delete'),
        ('LOGIN','Login'),
        ('LOGOUT','Logout'),
    ]

    user=models.ForeignKey(User,on_delete=models.CASCADE)
    action=models.CharField(max_length=20,choices=ACTIONS)
    model_name=models.CharField(max_length=100)
    object_id=models.PositiveIntegerField()
    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username}-{self.action}"
