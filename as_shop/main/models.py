from django.db import models


class Categories(models.Model):
    name = models.CharField(max_length=200)
    image = models.ImageField(upload_to='categories/', blank=True, null=True)
    def __str__(self):
        return self.name

class Products(models.Model):
    name = models.CharField(max_length=200)
    adjective = models.BooleanField(default=False)
    description = models.TextField()
    price = models.IntegerField(null = True)
    image = models.ImageField(upload_to='products/', blank=True, null=True)
    category = models.ForeignKey(Categories,on_delete=models.CASCADE , null=True)
    discount = models.BooleanField(default=False,null=True)
    price_with_discount = models.IntegerField(null=True,default=None)
    def __str__(self):
        return self.name
    
