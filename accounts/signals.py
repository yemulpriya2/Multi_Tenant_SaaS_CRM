from django.db.models.signals import post_save
from django.dispatch import receiver
from crm.audit_models import AuditLog
from .models import User

@receiver(post_save,sender=User)
def user_created(sender,instance,created,**kwargs):
    if created:
        AuditLog.objects.ccreate(
            user=instance,
            action='CREATE',
            model_name='User',
            object_id=instance.id,
        )