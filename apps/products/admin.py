from django.contrib import admin

from apps.products.models import Product

@admin.register(Product)
class UserAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'product_price')
