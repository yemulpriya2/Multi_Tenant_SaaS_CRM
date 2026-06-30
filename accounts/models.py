from django.db import models
from django.contrib.auth.models import AbstractUser, Group, Permission
from companies.models import Company

# Create your models here.
class User(AbstractUser):
    company=models.ForeignKey(Company,on_delete=models.CASCADE,related_name='employees',null=True,blank=True)
    phone=models.CharField(max_length=20,blank=True)
    designation=models.CharField(max_length=100,blank=True)
    is_company_admin=models.BooleanField(default=False)
    groups=models.ManyToManyField(Group,related_name='custom_user_groups',blank=True)
    user_permissions=models.ManyToManyField(Permission,related_name='custom_user_permissions',blank=True)

    def __str__(self):
        return self.username
