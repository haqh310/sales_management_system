from django.db import models
from sale.models import Shop

# Create your models here.
class Order(models.Model):
    STATUS_CHOICES = (
        ('AWAITING_SHIPMENT', 'AWAITING_SHIPMENT'),
        ('AWAITING_COLLECTION', 'AWAITING_COLLECTION'),
        ('IN_TRANSIT', 'IN_TRANSIT'),
        ('DELIVERED', 'DELIVERED'),
        ('COMPLETED', 'COMPLETED'),
        ('CANCELLED', 'CANCELLED'),
        ('UNPAID', 'UNPAID'),
        ('ON_HOLD', 'ON_HOLD'),
    )
    id = models.CharField(max_length=100, unique=True, primary_key=True)
    status = models.CharField(max_length=100, choices=STATUS_CHOICES)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField()
    shop = models.ForeignKey(Shop, on_delete=models.CASCADE, default=None)

    def __str__(self):
        return f"Order {self.id}" 