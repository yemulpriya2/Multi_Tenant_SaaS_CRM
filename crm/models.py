from django.db import models
from companies.models import Company
from .managers import *

# Create your models here.
class Customer(models.Model):
    company=models.ForeignKey(Company,on_delete=models.CASCADE,related_name='customers')
    name=models.CharField(max_length=150)
    email=models.EmailField()
    phone=models.CharField(max_length=20)
    city=models.CharField(max_length=100)
    created_at=models.DateTimeField(auto_now_add=True)
    is_deleted=models.BooleanField(default=False)
    objects=CustomerManager()


    def __str__(self):
        return self.name
    

class Lead(models.Model):
    STATUS=[
        ('NEW','New'),
        ('CONTACTED','Contacted'),
        ('QUALIFIED','Qualified'),
        ('LOST','Lost'),
    ]

    company=models.ForeignKey(Company,on_delete=models.CASCADE,related_name='leads')
    customer=models.ForeignKey(Customer,on_delete=models.SET_NULL,null=True)
    assigned_to=models.ForeignKey('accounts.User',on_delete=models.SET_NULL,null=True)
    status=models.CharField(max_length=20,choices=STATUS,default='NEW')
    notes=models.TextField(blank=True)
    created_at=models.DateTimeField(auto_now_add=True)
    objects=LeadManager()

    def __str__(self):
        return f"{self.customer.name}-{self.status}"
    


class Task(models.Model):
    assigned_to=models.ForeignKey('accounts.User',on_delete=models.CASCADE)
    lead=models.ForeignKey(Lead,on_delete=models.CASCADE)
    title=models.CharField(max_length=200)
    description=models.TextField()
    completed=models.BooleanField(default=False)
    due_date=models.DateField()
    created_at=models.DateTimeField(auto_now_add=True)
    objects=TaskManager()

    def __str__(self):
        return self.title
    

