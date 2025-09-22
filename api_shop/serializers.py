from rest_framework import serializers
from shop.models import (
    Category, Subcategory, Product, ProductImage, Review, 
    Warehouse, ProductStock, Order, OrderItem
)


class CategorySerializer(serializers.ModelSerializer):
    """Сериализатор для категорий"""
    
    class Meta:
        model = Category
        fields = ['name', 'slug', 'description', 'image', 'is_active', 'sort_order', 'created_at', 'updated_at']
        read_only_fields = ['slug', 'created_at', 'updated_at']


class SubcategorySerializer(serializers.ModelSerializer):
    """Сериализатор для подкатегорий"""
    category_name = serializers.CharField(source='category.name', read_only=True)
    
    class Meta:
        model = Subcategory
        fields = ['category', 'category_name', 'name', 'slug', 'description', 'image', 'is_active', 'sort_order', 'created_at', 'updated_at']
        read_only_fields = ['slug', 'created_at', 'updated_at']


class ProductImageSerializer(serializers.ModelSerializer):
    """Сериализатор для изображений товаров"""
    
    class Meta:
        model = ProductImage
        fields = ['image', 'alt_text', 'is_primary', 'sort_order', 'created_at']
        read_only_fields = ['created_at']


class ProductSerializer(serializers.ModelSerializer):
    """Сериализатор для товаров"""
    subcategory_name = serializers.CharField(source='subcategory.name', read_only=True)
    category_name = serializers.CharField(source='subcategory.category.name', read_only=True)
    images = ProductImageSerializer(many=True, read_only=True)
    discount_percentage = serializers.ReadOnlyField()
    
    class Meta:
        model = Product
        fields = [
            'subcategory', 'subcategory_name', 'category_name', 'name', 'description', 
            'short_description', 'sku', 'price', 'discount_price', 'current_price',
            'discount_percentage', 'material', 'color', 'size', 'weight', 'dimensions',
            'is_active', 'is_featured', 'rating', 'review_count', 'images',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['current_price', 'discount_percentage', 'rating', 'review_count', 'created_at', 'updated_at']


class ProductListSerializer(serializers.ModelSerializer):
    """Краткий сериализатор для списка товаров"""
    subcategory_name = serializers.CharField(source='subcategory.name', read_only=True)
    category_name = serializers.CharField(source='subcategory.category.name', read_only=True)
    primary_image = serializers.SerializerMethodField()
    discount_percentage = serializers.ReadOnlyField()
    
    class Meta:
        model = Product
        fields = [
            'name', 'short_description', 'sku', 'price', 'discount_price', 
            'current_price', 'discount_percentage', 'subcategory_name', 
            'category_name', 'is_featured', 'rating', 'primary_image'
        ]
    
    def get_primary_image(self, obj):
        """Получаем основное изображение товара"""
        primary_image = obj.images.filter(is_primary=True).first()
        if primary_image:
            return primary_image.image.url
        first_image = obj.images.first()
        if first_image:
            return first_image.image.url
        return None


class ReviewSerializer(serializers.ModelSerializer):
    """Сериализатор для отзывов"""
    user_name = serializers.CharField(source='user.username', read_only=True)
    product_name = serializers.CharField(source='product.name', read_only=True)
    
    class Meta:
        model = Review
        fields = ['product', 'product_name', 'user', 'user_name', 'rating', 'comment', 'is_active', 'created_at', 'updated_at']
        read_only_fields = ['user', 'created_at', 'updated_at']


class WarehouseSerializer(serializers.ModelSerializer):
    """Сериализатор для складов"""
    
    class Meta:
        model = Warehouse
        fields = ['name', 'address', 'is_active', 'created_at']
        read_only_fields = ['created_at']


class ProductStockSerializer(serializers.ModelSerializer):
    """Сериализатор для остатков товаров"""
    product_name = serializers.CharField(source='product.name', read_only=True)
    warehouse_name = serializers.CharField(source='warehouse.name', read_only=True)
    available_quantity = serializers.ReadOnlyField()
    
    class Meta:
        model = ProductStock
        fields = ['product', 'product_name', 'warehouse', 'warehouse_name', 'quantity', 'reserved_quantity', 'available_quantity', 'updated_at']
        read_only_fields = ['available_quantity', 'updated_at']


class OrderItemSerializer(serializers.ModelSerializer):
    """Сериализатор для элементов заказа"""
    product_name = serializers.CharField(source='product.name', read_only=True)
    product_sku = serializers.CharField(source='product.sku', read_only=True)
    total_price = serializers.ReadOnlyField()
    
    class Meta:
        model = OrderItem
        fields = ['product', 'product_name', 'product_sku', 'quantity', 'price', 'total_price']
        read_only_fields = ['total_price']


class OrderSerializer(serializers.ModelSerializer):
    """Сериализатор для заказов"""
    user_name = serializers.CharField(source='user.username', read_only=True)
    items = OrderItemSerializer(many=True, read_only=True)
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    delivery_method_display = serializers.CharField(source='get_delivery_method_display', read_only=True)
    
    class Meta:
        model = Order
        fields = [
            'user', 'user_name', 'status', 'status_display', 'delivery_method', 
            'delivery_method_display', 'delivery_address', 'phone', 'email',
            'total_price', 'notes', 'items', 'created_at', 'updated_at'
        ]
        read_only_fields = ['user', 'total_price', 'created_at', 'updated_at']


class OrderCreateSerializer(serializers.ModelSerializer):
    """Сериализатор для создания заказов"""
    items = OrderItemSerializer(many=True)
    
    class Meta:
        model = Order
        fields = [
            'delivery_method', 'delivery_address', 'phone', 'email',
            'notes', 'items'
        ]
    
    def create(self, validated_data):
        """Создание заказа с элементами"""
        items_data = validated_data.pop('items')
        order = Order.objects.create(**validated_data)
        
        for item_data in items_data:
            OrderItem.objects.create(order=order, **item_data)
        
        return order


class OrderListSerializer(serializers.ModelSerializer):
    """Краткий сериализатор для списка заказов"""
    user_name = serializers.CharField(source='user.username', read_only=True)
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    items_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Order
        fields = [
            'user_name', 'status', 'status_display', 'delivery_method',
            'total_price', 'items_count', 'created_at'
        ]
    
    def get_items_count(self, obj):
        """Получаем количество товаров в заказе"""
        return obj.items.count()
