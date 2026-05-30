from django.db import models
from django.contrib.auth.models import User


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    outlet_location = models.CharField(max_length=255)

    def __str__(self):
        return f"{self.user.username} - {self.outlet_location}"


class Product(models.Model):
    name = models.CharField(max_length=100)
    current_stock = models.PositiveIntegerField(default=0)
    min_stock_level = models.PositiveIntegerField(default=10)

    def __str__(self):
        return self.name

    @property
    def stock_percentage(self):

        if self.min_stock_level == 0:
            return 100
        
        percentage = (self.current_stock / self.min_stock_level) * 50 
        return min(percentage, 100) 


class Requisition(models.Model):
    STATUS_CHOICES = [('PENDING', 'Pending'), ('APPROVED', 'Approved'), ('REJECTED', 'Rejected'), ('NEXT_DAY', 'Next Day'), ('DELIVERED', 'Delivered')]
    product = models.ForeignKey('Product', on_delete=models.CASCADE, related_name='requisitions')
    quantity = models.PositiveIntegerField(default=1)
    manager = models.ForeignKey(User, on_delete=models.CASCADE, related_name='my_requests')
    delivery_date = models.DateField()
    optional_note = models.TextField(blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Req {self.id} - {self.product.name} ({self.quantity} units)"



class RequisitionItem(models.Model):
    requisition = models.ForeignKey(Requisition, related_name='items', on_delete=models.CASCADE)
    item = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.item.name} ({self.quantity})"