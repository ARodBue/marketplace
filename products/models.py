from django.db import models

from django.contrib.auth.models import User

# Create your models here.
class Products(models.Model):
    
    name = models.CharField(max_length=200)
    
    description = models.TextField()
    
    amount = models.IntegerField()
    
    price = models.DecimalField(max_digits=6, decimal_places=2)
    
    seller = models.ForeignKey(User, on_delete=models.CASCADE)
    
    avaliable = models.BooleanField(default=True)
    
    image = models.ImageField(upload_to='products', null=True, blank=True)
    
    def __str__(self):
        return self.name