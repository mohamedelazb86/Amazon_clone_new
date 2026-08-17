from django.contrib import admin


from .models import Product,ProductImage,Review,Brand


class ProductImageInline(admin.TabularInline):
    model=ProductImage


class ProductAdmin(admin.ModelAdmin):
    list_display=['name','price','flag']
    search_fields=['title','subtitle','descriptions']
    list_filter=['flag','brand']
    
    inlines=[ProductImageInline]
    
    



admin.site.register(Product,ProductAdmin)
admin.site.register(ProductImage)
admin.site.register(Review)
admin.site.register(Brand)
