from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.
class EventUserModel(AbstractUser):
    full_name = models.CharField(max_length=100,null=True)
    phone_number = models.PositiveIntegerField(null=True)
 
class EventModel(models.Model):
     EVENT_TYPE = [
         ('Conference', 'Conference'),
         ('Concert', 'Concert'),
         ('Wedding', 'Wedding')
     ]
     
     STATUS_TYPE = [
         ('NotStarted', 'NotStarted'),
         ('InProgress', 'InProgress'),
         ('Completed', 'Completed'),
     ]
     event_title= models.CharField(max_length=100,null=True)
     event_type = models.CharField(choices=EVENT_TYPE,max_length=100,null=True)
     event_description = models.TextField(null=True)
     event_date = models.DateField(null=True)
     status = models.CharField(choices=STATUS_TYPE, max_length=100, null=True)
     location = models.CharField(max_length=100,null=True)
     created_at = models.DateField(auto_now_add=True,null=True)
     
     
     
     