import django_filters
from django.db.models import Q
from shop.models import Product, Category, Subcategory, Order


class ProductFilter(django_filters.FilterSet):
    """Фильтр для товаров"""
    
    # Фильтр по цене
    min_price = django_filters.NumberFilter(field_name='price', lookup_expr='gte')
    max_price = django_filters.NumberFilter(field_name='price', lookup_expr='lte')
    
    # Фильтр по категории
    category = django_filters.ModelChoiceFilter(
        queryset=Category.objects.filter(is_active=True),
        field_name='subcategory__category'
    )
    
    # Фильтр по подкатегории
    subcategory = django_filters.ModelChoiceFilter(
        queryset=Subcategory.objects.filter(is_active=True)
    )
    
    # Фильтр по материалу
    material = django_filters.CharFilter(field_name='material', lookup_expr='icontains')
    
    # Фильтр по цвету
    color = django_filters.CharFilter(field_name='color', lookup_expr='icontains')
    
    # Фильтр по размеру
    size = django_filters.CharFilter(field_name='size', lookup_expr='icontains')
    
    # Фильтр по рейтингу
    min_rating = django_filters.NumberFilter(field_name='rating', lookup_expr='gte')
    
    # Фильтр по наличию скидки
    has_discount = django_filters.BooleanFilter(field_name='discount_price', lookup_expr='isnull')
    
    # Фильтр по рекомендуемым товарам
    is_featured = django_filters.BooleanFilter(field_name='is_featured')
    
    # Фильтр по активности
    is_active = django_filters.BooleanFilter(field_name='is_active')
    
    # Поиск по нескольким полям
    search = django_filters.CharFilter(method='filter_search')
    
    class Meta:
        model = Product
        fields = ['category', 'subcategory', 'material', 'color', 'size', 'min_price', 'max_price', 'min_rating', 'has_discount', 'is_featured', 'is_active', 'search']
    
    def filter_search(self, queryset, name, value):
        """Поиск по названию, описанию и артикулу"""
        if value:
            return queryset.filter(
                Q(name__icontains=value) |
                Q(description__icontains=value) |
                Q(short_description__icontains=value) |
                Q(sku__icontains=value) |
                Q(material__icontains=value) |
                Q(color__icontains=value)
            )
        return queryset


class CategoryFilter(django_filters.FilterSet):
    """Фильтр для категорий"""
    
    # Поиск по названию и описанию
    search = django_filters.CharFilter(method='filter_search')
    
    # Фильтр по активности
    is_active = django_filters.BooleanFilter(field_name='is_active')
    
    class Meta:
        model = Category
        fields = ['is_active', 'search']
    
    def filter_search(self, queryset, name, value):
        """Поиск по названию и описанию"""
        if value:
            return queryset.filter(
                Q(name__icontains=value) |
                Q(description__icontains=value)
            )
        return queryset


class SubcategoryFilter(django_filters.FilterSet):
    """Фильтр для подкатегорий"""
    
    # Фильтр по категории
    category = django_filters.ModelChoiceFilter(
        queryset=Category.objects.filter(is_active=True)
    )
    
    # Поиск по названию и описанию
    search = django_filters.CharFilter(method='filter_search')
    
    # Фильтр по активности
    is_active = django_filters.BooleanFilter(field_name='is_active')
    
    class Meta:
        model = Subcategory
        fields = ['category', 'is_active', 'search']
    
    def filter_search(self, queryset, name, value):
        """Поиск по названию и описанию"""
        if value:
            return queryset.filter(
                Q(name__icontains=value) |
                Q(description__icontains=value) |
                Q(category__name__icontains=value)
            )
        return queryset


class OrderFilter(django_filters.FilterSet):
    """Фильтр для заказов"""
    
    # Фильтр по статусу
    status = django_filters.ChoiceFilter(choices=Order.STATUS_CHOICES)
    
    # Фильтр по способу доставки
    delivery_method = django_filters.ChoiceFilter(choices=Order.DELIVERY_METHOD_CHOICES)
    
    # Фильтр по дате создания
    created_after = django_filters.DateFilter(field_name='created_at', lookup_expr='gte')
    created_before = django_filters.DateFilter(field_name='created_at', lookup_expr='lte')
    
    # Фильтр по общей стоимости
    min_total = django_filters.NumberFilter(field_name='total_price', lookup_expr='gte')
    max_total = django_filters.NumberFilter(field_name='total_price', lookup_expr='lte')
    
    class Meta:
        model = Order
        fields = ['status', 'delivery_method', 'created_after', 'created_before', 'min_total', 'max_total']
