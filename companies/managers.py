from django.db import models

class CompanyManager(models.Manager):

    def active(self):
        return self.filter(is_active=True)
    

    def inactive(self):
        return self.filter(is_active=False)
    
    