from django.db import models
from products.models import ProductVariant 

class Order(models.Model):
    name = models.CharField(max_length=50)
    city = models.CharField(max_length=100)
    paid = models.BooleanField(default=False)
    status = models.CharField(max_length=20, default='pending') # pending, processing, completed, cancelled
    total_price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ('-created',)

    def __str__(self):
        return f'Order {self.id}'

class OrderItem(models.Model):
    order = models.ForeignKey(Order, related_name='items', on_delete=models.CASCADE)
    product_variant = models.ForeignKey(ProductVariant, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return str(self.id)
