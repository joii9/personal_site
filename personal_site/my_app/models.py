from django.db import models

# Create your models here.

class Project(models.Model):
    name= models.CharField()
    link= models.CharField()

    def get_absolute_url(self):
        return '/projects'
    
    def __str__(self):
        return f"{self.name}: {self.link}"

