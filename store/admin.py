from django.contrib import admin
from .models import product, Cart, Order

# Register your models here.

admin.site.register(product)
admin.site.register(Cart)
admin.site.register(Order)

