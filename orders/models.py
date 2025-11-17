from django.db import models
# Create your models here.
class Order(models.Model):
    STATUS_CHOICES =[
        ('pending', 'Pending'),
        ('delivered', 'Delivered'),
        ('cancelled', 'Cancelled'),
    ]
    user = models.ForeignKey('accounts.User', on_delete=models.CASCADE)
    total = models.IntegerField()
    status = models.CharField(max_length=100, choices=STATUS_CHOICES, default='pending')
    delivery_address = models.CharField(max_length=255)
    phone = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order {self.id} by {self.user.id}"

class OrderItem(models.Model):
    order = models.ForeignKey('orders.Order',on_delete=models.CASCADE)
    product = models.ForeignKey('products.Product', on_delete=models.CASCADE)
    quantity = models.IntegerField()
    price = models.DecimalField(max_digits=30, decimal_places=2)

        
    def __str__(self):
        return f"OrderItem {self.id} for Order {self.order.id}"