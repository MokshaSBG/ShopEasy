from django.db import models

# Create your models here.
class Products(models.Model):
    name = models.CharField(max_length=200)
    simpleDiscription = models.CharField(max_length=200)
    type = models.CharField(max_length=200)
    price = models.FloatField()
    image = models.ImageField(upload_to='products/images/')
    features = models.CharField(max_length=1000)
