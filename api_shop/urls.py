from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    CategoryViewSet, SubcategoryViewSet, ProductViewSet, 
    ProductImageViewSet, ReviewViewSet, WarehouseViewSet,
    ProductStockViewSet, OrderViewSet, OrderItemViewSet
)

# Создаем роутер для автоматической генерации URL
router = DefaultRouter()
router.register(r'categories', CategoryViewSet)
router.register(r'subcategories', SubcategoryViewSet)
router.register(r'products', ProductViewSet)
router.register(r'product-images', ProductImageViewSet)
router.register(r'reviews', ReviewViewSet)
router.register(r'warehouses', WarehouseViewSet)
router.register(r'product-stocks', ProductStockViewSet)
router.register(r'orders', OrderViewSet)
router.register(r'order-items', OrderItemViewSet)

# URL patterns
urlpatterns = [
    # API endpoints
    path('', include(router.urls)),
    
    # Дополнительные endpoints
    path('api-auth/', include('rest_framework.urls')),
]
