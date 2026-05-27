from django.db import models

# Create your models here.
class Product(models.Model):
    product_id = models.AutoField(primary_key=True)
    product_name = models.CharField(max_length=100)
    product_description = models.TextField()
    product_price = models.FloatField()
    product_quantity = models.IntegerField()


class Cart(models.Model):
    cart_id = models.AutoField(primary_key=True)
    p_id=models.IntegerField()
    product_price = models.FloatField()