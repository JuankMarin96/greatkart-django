from django.contrib import admin

from store.models import Product

class ProductAdmin(admin.ModelAdmin):
    prepopulated_fields = {"slug": ("product_name",)}
    fieldsets = ()

# Register your models here.
admin.site.register(Product,ProductAdmin)