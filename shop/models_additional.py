# Дополнительные модели для shop/models.py

class ProductImage(models.Model):
    """Модель изображения товара"""
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='images', verbose_name='Товар')
    image = models.ImageField(upload_to='products/', verbose_name='Изображение')
    alt_text = models.CharField(max_length=200, blank=True, null=True, verbose_name='Альтернативный текст')
    is_primary = models.BooleanField(default=False, verbose_name='Основное изображение')
    sort_order = models.IntegerField(default=0, verbose_name='Порядок сортировки')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Создано')
    
    class Meta:
        db_table = 'product_images'
        verbose_name = 'Изображение товара'
        verbose_name_plural = 'Изображения товаров'
        ordering = ['sort_order', 'created_at']
    
    def __str__(self):
        return f"{self.product.name} - Изображение {self.id}"


class Order(models.Model):
    """Модель заказа"""
    STATUS_CHOICES = [
        ('pending', 'Ожидает обработки'),
        ('processing', 'В обработке'),
        ('shipped', 'Отправлен'),
        ('delivered', 'Доставлен'),
        ('cancelled', 'Отменен'),
    ]
    
    PAYMENT_STATUS_CHOICES = [
        ('pending', 'Ожидает оплаты'),
        ('paid', 'Оплачен'),
        ('failed', 'Ошибка оплаты'),
        ('refunded', 'Возвращен'),
    ]
    
    PAYMENT_METHOD_CHOICES = [
        ('cash', 'Наличные'),
        ('card', 'Банковская карта'),
        ('online', 'Онлайн оплата'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='orders', verbose_name='Пользователь')
    order_number = models.CharField(max_length=20, unique=True, verbose_name='Номер заказа')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending', verbose_name='Статус')
    total_amount = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Общая сумма')
    shipping_cost = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, verbose_name='Стоимость доставки')
    discount_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, verbose_name='Размер скидки')
    payment_method = models.CharField(max_length=50, choices=PAYMENT_METHOD_CHOICES, verbose_name='Способ оплаты')
    payment_status = models.CharField(max_length=20, choices=PAYMENT_STATUS_CHOICES, default='pending', verbose_name='Статус оплаты')
    shipping_address = models.TextField(verbose_name='Адрес доставки')
    billing_address = models.TextField(blank=True, null=True, verbose_name='Адрес для выставления счета')
    notes = models.TextField(blank=True, null=True, verbose_name='Примечания')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Создано')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Обновлено')
    
    class Meta:
        db_table = 'orders'
        verbose_name = 'Заказ'
        verbose_name_plural = 'Заказы'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Заказ #{self.order_number}"


class OrderItem(models.Model):
    """Модель позиции заказа"""
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items', verbose_name='Заказ')
    product = models.ForeignKey(Product, on_delete=models.CASCADE, verbose_name='Товар')
    quantity = models.IntegerField(validators=[MinValueValidator(1)], verbose_name='Количество')
    unit_price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Цена за единицу')
    total_price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Общая стоимость')
    
    class Meta:
        db_table = 'order_items'
        verbose_name = 'Позиция заказа'
        verbose_name_plural = 'Позиции заказов'
    
    def __str__(self):
        return f"{self.product.name} x {self.quantity}"
    
    def save(self, *args, **kwargs):
        self.total_price = self.quantity * self.unit_price
        super().save(*args, **kwargs)


class Review(models.Model):
    """Модель отзыва"""
    RATING_CHOICES = [
        (1, '1 звезда'),
        (2, '2 звезды'),
        (3, '3 звезды'),
        (4, '4 звезды'),
        (5, '5 звезд'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reviews', verbose_name='Пользователь')
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='reviews', verbose_name='Товар')
    rating = models.IntegerField(choices=RATING_CHOICES, validators=[MinValueValidator(1), MaxValueValidator(5)], verbose_name='Рейтинг')
    title = models.CharField(max_length=200, blank=True, null=True, verbose_name='Заголовок')
    comment = models.TextField(blank=True, null=True, verbose_name='Комментарий')
    is_verified = models.BooleanField(default=False, verbose_name='Проверенный отзыв')
    is_approved = models.BooleanField(default=True, verbose_name='Одобрен')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Создано')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Обновлено')
    
    class Meta:
        db_table = 'reviews'
        verbose_name = 'Отзыв'
        verbose_name_plural = 'Отзывы'
        ordering = ['-created_at']
        unique_together = ['user', 'product']  # Один пользователь может оставить только один отзыв на товар
    
    def __str__(self):
        return f"{self.user.username} - {self.product.name} ({self.rating} звезд)"


class Warehouse(models.Model):
    """Модель склада"""
    name = models.CharField(max_length=100, verbose_name='Название')
    address = models.TextField(verbose_name='Адрес')
    phone = models.CharField(max_length=20, blank=True, null=True, verbose_name='Телефон')
    email = models.EmailField(blank=True, null=True, verbose_name='Email')
    is_active = models.BooleanField(default=True, verbose_name='Активен')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Создано')
    
    class Meta:
        db_table = 'warehouses'
        verbose_name = 'Склад'
        verbose_name_plural = 'Склады'
        ordering = ['name']
    
    def __str__(self):
        return self.name


class ProductStock(models.Model):
    """Модель остатков товаров на складе"""
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='stock', verbose_name='Товар')
    warehouse = models.ForeignKey(Warehouse, on_delete=models.CASCADE, related_name='stock', verbose_name='Склад')
    quantity = models.IntegerField(default=0, verbose_name='Количество')
    reserved_quantity = models.IntegerField(default=0, verbose_name='Зарезервировано')
    min_stock_level = models.IntegerField(default=0, verbose_name='Минимальный уровень')
    last_updated = models.DateTimeField(auto_now=True, verbose_name='Последнее обновление')
    
    class Meta:
        db_table = 'product_stock'
        verbose_name = 'Остаток товара'
        verbose_name_plural = 'Остатки товаров'
        unique_together = ['product', 'warehouse']  # Один товар может быть только на одном складе
    
    def __str__(self):
        return f"{self.product.name} - {self.warehouse.name} ({self.quantity} шт.)"
    
    @property
    def available_quantity(self):
        """Возвращает доступное количество (общее - зарезервированное)"""
        return self.quantity - self.reserved_quantity
    
    @property
    def is_low_stock(self):
        """Проверяет, низкий ли уровень остатков"""
        return self.available_quantity <= self.min_stock_level
