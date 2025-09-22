from django.contrib import admin
from .models import (
    Category, Subcategory, Product, ProductImage, 
    Review, Warehouse, ProductStock
)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'is_active', 'created_at']
    list_filter = ['is_active', 'created_at']
    search_fields = ['name', 'description']
    prepopulated_fields = {'slug': ('name',)}
    ordering = ['name']


@admin.register(Subcategory)
class SubcategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'slug', 'is_active', 'created_at']
    list_filter = ['category', 'is_active', 'created_at']
    search_fields = ['name', 'description']
    prepopulated_fields = {'slug': ('name',)}
    ordering = ['category', 'name']


class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 1


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'sku', 'subcategory', 'price', 'current_price', 'is_active', 'is_featured', 'rating', 'created_at']
    list_filter = ['subcategory__category', 'subcategory', 'is_active', 'is_featured', 'material', 'color', 'created_at']
    search_fields = ['name', 'sku', 'description']
    prepopulated_fields = {'sku': ('name',)}
    inlines = [ProductImageInline]
    ordering = ['-created_at']
    
    fieldsets = (
        ('Основная информация', {
            'fields': ('name', 'sku', 'subcategory', 'description', 'short_description')
        }),
        ('Цены', {
            'fields': ('price', 'discount_price')
        }),
        ('Характеристики', {
            'fields': ('material', 'color', 'size', 'weight', 'dimensions')
        }),
        ('Статус', {
            'fields': ('is_active', 'is_featured')
        }),
    )


@admin.register(ProductImage)
class ProductImageAdmin(admin.ModelAdmin):
    list_display = ['product', 'is_primary', 'sort_order', 'created_at']
    list_filter = ['is_primary', 'created_at']
    search_fields = ['product__name', 'alt_text']
    ordering = ['product', 'sort_order']


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ['product', 'user', 'rating', 'is_active', 'created_at']
    list_filter = ['rating', 'is_active', 'created_at']
    search_fields = ['product__name', 'user__username', 'comment']
    ordering = ['-created_at']


@admin.register(Warehouse)
class WarehouseAdmin(admin.ModelAdmin):
    list_display = ['name', 'address', 'is_active', 'created_at']
    list_filter = ['is_active', 'created_at']
    search_fields = ['name', 'address']
    ordering = ['name']


@admin.register(ProductStock)
class ProductStockAdmin(admin.ModelAdmin):
    list_display = ['product', 'warehouse', 'quantity', 'reserved_quantity', 'available_quantity', 'updated_at']
    list_filter = ['warehouse', 'updated_at']
    search_fields = ['product__name', 'warehouse__name']
    ordering = ['product__name']