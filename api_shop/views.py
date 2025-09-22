from rest_framework import viewsets, filters, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Q

from shop.models import (
    Category, Subcategory, Product, ProductImage, Review, 
    Warehouse, ProductStock, Order, OrderItem
)
from .serializers import (
    CategorySerializer, SubcategorySerializer, ProductSerializer, 
    ProductListSerializer, ProductImageSerializer, ReviewSerializer,
    WarehouseSerializer, ProductStockSerializer, OrderSerializer,
    OrderListSerializer, OrderCreateSerializer, OrderItemSerializer
)
from .permissions import (
    IsOwnerOrReadOnly, IsAdminOrReadOnly, IsOwnerOrAdmin,
    IsAdminOrOwnerOrReadOnly
)
from .filters import ProductFilter, CategoryFilter, SubcategoryFilter, OrderFilter


class CategoryViewSet(viewsets.ModelViewSet):
    """ViewSet для категорий"""
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsAdminOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = CategoryFilter
    search_fields = ['name', 'description']
    ordering_fields = ['name', 'sort_order', 'created_at']
    ordering = ['sort_order', 'name']
    
    def get_queryset(self):
        """Фильтрация только активных категорий для неавторизованных пользователей"""
        queryset = Category.objects.all()
        if not self.request.user.is_staff:
            queryset = queryset.filter(is_active=True)
        return queryset


class SubcategoryViewSet(viewsets.ModelViewSet):
    """ViewSet для подкатегорий"""
    queryset = Subcategory.objects.all()
    serializer_class = SubcategorySerializer
    permission_classes = [IsAdminOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = SubcategoryFilter
    search_fields = ['name', 'description', 'category__name']
    ordering_fields = ['name', 'sort_order', 'created_at']
    ordering = ['name']
    
    def get_queryset(self):
        """Фильтрация только активных подкатегорий для неавторизованных пользователей"""
        queryset = Subcategory.objects.all()
        if not self.request.user.is_staff:
            queryset = queryset.filter(is_active=True, category__is_active=True)
        return queryset


class ProductViewSet(viewsets.ModelViewSet):
    """ViewSet для товаров"""
    queryset = Product.objects.all()
    permission_classes = [IsAdminOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = ProductFilter
    search_fields = ['name', 'description', 'short_description', 'sku', 'material', 'color']
    ordering_fields = ['name', 'price', 'rating', 'created_at']
    ordering = ['-created_at']
    
    def get_serializer_class(self):
        """Выбор сериализатора в зависимости от действия"""
        if self.action == 'list':
            return ProductListSerializer
        return ProductSerializer
    
    def get_queryset(self):
        """Фильтрация только активных товаров для неавторизованных пользователей"""
        queryset = Product.objects.all()
        if not self.request.user.is_staff:
            queryset = queryset.filter(
                is_active=True, 
                subcategory__is_active=True,
                subcategory__category__is_active=True
            )
        return queryset
    
    @action(detail=False, methods=['get'])
    def featured(self, request):
        """Получение рекомендуемых товаров"""
        featured_products = self.get_queryset().filter(is_featured=True)
        serializer = self.get_serializer(featured_products, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def discounted(self, request):
        """Получение товаров со скидкой"""
        discounted_products = self.get_queryset().filter(discount_price__isnull=False)
        serializer = self.get_serializer(discounted_products, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def by_category(self, request):
        """Получение товаров по категории"""
        category_id = request.query_params.get('category_id')
        if category_id:
            products = self.get_queryset().filter(subcategory__category_id=category_id)
            serializer = self.get_serializer(products, many=True)
            return Response(serializer.data)
        return Response({'error': 'category_id parameter is required'}, status=status.HTTP_400_BAD_REQUEST)


class ProductImageViewSet(viewsets.ModelViewSet):
    """ViewSet для изображений товаров"""
    queryset = ProductImage.objects.all()
    serializer_class = ProductImageSerializer
    permission_classes = [IsAdminOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    ordering_fields = ['sort_order', 'created_at']
    ordering = ['sort_order', 'created_at']


class ReviewViewSet(viewsets.ModelViewSet):
    """ViewSet для отзывов"""
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    permission_classes = [IsAdminOrOwnerOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['comment', 'product__name']
    ordering_fields = ['rating', 'created_at']
    ordering = ['-created_at']
    
    def get_queryset(self):
        """Фильтрация только активных отзывов"""
        queryset = Review.objects.all()
        if not self.request.user.is_staff:
            queryset = queryset.filter(is_active=True)
        return queryset
    
    def perform_create(self, serializer):
        """Автоматическое назначение пользователя при создании отзыва"""
        serializer.save(user=self.request.user)


class WarehouseViewSet(viewsets.ModelViewSet):
    """ViewSet для складов"""
    queryset = Warehouse.objects.all()
    serializer_class = WarehouseSerializer
    permission_classes = [IsAdminOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'address']
    ordering_fields = ['name', 'created_at']
    ordering = ['name']


class ProductStockViewSet(viewsets.ModelViewSet):
    """ViewSet для остатков товаров"""
    queryset = ProductStock.objects.all()
    serializer_class = ProductStockSerializer
    permission_classes = [IsAdminOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    ordering_fields = ['quantity', 'updated_at']
    ordering = ['product__name']


class OrderViewSet(viewsets.ModelViewSet):
    """ViewSet для заказов"""
    queryset = Order.objects.all()
    permission_classes = [IsOwnerOrAdmin]
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_class = OrderFilter
    ordering_fields = ['created_at', 'total_price', 'status']
    ordering = ['-created_at']
    
    def get_serializer_class(self):
        """Выбор сериализатора в зависимости от действия"""
        if self.action == 'create':
            return OrderCreateSerializer
        elif self.action == 'list':
            return OrderListSerializer
        return OrderSerializer
    
    def get_queryset(self):
        """Фильтрация заказов по пользователю"""
        queryset = Order.objects.all()
        if not self.request.user.is_staff:
            queryset = queryset.filter(user=self.request.user)
        return queryset
    
    def perform_create(self, serializer):
        """Автоматическое назначение пользователя при создании заказа"""
        serializer.save(user=self.request.user)
    
    @action(detail=False, methods=['get'])
    def my_orders(self, request):
        """Получение заказов текущего пользователя"""
        orders = self.get_queryset().filter(user=request.user)
        serializer = self.get_serializer(orders, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'])
    def change_status(self, request, pk=None):
        """Изменение статуса заказа (только для администраторов)"""
        if not request.user.is_staff:
            return Response({'error': 'Permission denied'}, status=status.HTTP_403_FORBIDDEN)
        
        order = self.get_object()
        new_status = request.data.get('status')
        
        if new_status not in dict(Order.STATUS_CHOICES):
            return Response({'error': 'Invalid status'}, status=status.HTTP_400_BAD_REQUEST)
        
        order.status = new_status
        order.save()
        
        serializer = self.get_serializer(order)
        return Response(serializer.data)


class OrderItemViewSet(viewsets.ModelViewSet):
    """ViewSet для элементов заказа"""
    queryset = OrderItem.objects.all()
    serializer_class = OrderItemSerializer
    permission_classes = [IsAdminOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    ordering_fields = ['quantity', 'price']
    ordering = ['order', 'product__name']