from django.db import models
from django.utils import timezone

# Create your models here.

class ChaiVarity(models.Model):
    name=models.CharField(max_length=100)
    image=models.ImageField(upload_to='globall/')
    date_added=models.DateTimeField(default=timezone.now)
    Chai_Type=[('ML','masala'),('GR','ginger'),
               ('PL','plainchai')]  
    type=models.CharField(max_length=2,choices=Chai_Type)
    description=models.TextField(default='')
    price=models.IntegerField(default=0)
    
    def __str__(self):
        return self.name
     