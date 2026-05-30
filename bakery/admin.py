from django.contrib import admin
from .models import Product, Requisition
from .models import Requisition, RequisitionItem, Profile

admin.site.register(Product)
admin.site.register(Profile)

class RequisitionItemInline(admin.TabularInline):
    model = RequisitionItem
    extra = 1

@admin.register(Requisition)
class RequisitionAdmin(admin.ModelAdmin):
    list_display = ('id', 'manager', 'delivery_date', 'status', 'created_at')
    inlines = [RequisitionItemInline]