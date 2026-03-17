from django.db import models
from orders.models import Order
# Create your models here.

class Analysis(models.Model):
    date = models.DateField(blank=True, null=True, unique=True)
    total_orders = models.IntegerField()
    revenue = models.DecimalField(max_digits=10, decimal_places=2)
    profit = models.DecimalField(max_digits=10, decimal_places=2)
