from django.db.models.signals import pre_save
from django.dispatch import receiver
from django.core.exceptions import ValidationError
from .models import Requisition  # <--- ADD THIS IMPORT

# @receiver(pre_save, sender=Requisition)
# def handle_stock_on_approval(sender, instance, **kwargs):
#     if instance.pk:
#         previous_status = Requisition.objects.get(pk=instance.pk).status
        
#         if previous_status == 'PENDING' and instance.status == 'APPROVED':
#             product = instance.item
#             # CHECK: Can we fulfill this?
#             if product.current_stock >= instance.quantity:
#                 product.current_stock -= instance.quantity
#                 product.save()
#             else:
#                 # This stops the save and sends an error back to the dashboard
#                 raise ValidationError(f"Insufficient stock! Current: {product.current_stock}")


@receiver(pre_save, sender=Requisition)
def handle_stock_on_approval(sender, instance, **kwargs):
    if instance.pk:
        previous_status = Requisition.objects.get(pk=instance.pk).status
        if previous_status == 'PENDING' and instance.status == 'APPROVED':

            product = instance.product 
            
            if product.current_stock >= instance.quantity:
                product.current_stock -= instance.quantity
                product.save()
            else:
                raise ValidationError(
                    f"Insufficient stock for {product.name}! Available: {product.current_stock}"
                )