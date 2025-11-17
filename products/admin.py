from django.contrib import admin
from .models import Product

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'vendor', 'price', 'stock', 'status', 'created_at')
    list_filter = ('status', 'created_at', 'vendor')
    search_fields = ('name', 'description', 'vendor__username')
