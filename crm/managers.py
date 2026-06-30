from django.db import models

class CustomerManager(models.Manager):

    def for_company(self,company):
        return self.filter(company=company)
    

class LeadManager(models.Manager):
    def open_leads(self):
        return self.exclude(status='LOST')
    
    def for_company(self,company):
        return self.filter(company=company)
    

class TaskManager(models.Manager):
    def completed(self):
        return self.filter(completed=True)
    
    def pending(self):
        return self.filter(completed=False)
    
    