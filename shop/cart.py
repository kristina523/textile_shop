from decimal import Decimal
from django.conf import settings
from shop.models import Product

class Cart:
    """Класс для работы с корзиной в сессии"""
    
    def __init__(self, request):
        """
        Инициализация корзины
        """
        self.session = request.session
        cart = self.session.get(settings.CART_SESSION_ID)
        if not cart:
            # Сохраняем пустую корзину в сессии
            cart = self.session[settings.CART_SESSION_ID] = {}
        self.cart = cart

    def add(self, product, quantity=1, override_quantity=False):
        """
        Добавить товар в корзину или обновить его количество
        """
        product_id = str(product.id)
        if product_id not in self.cart:
            self.cart[product_id] = {
                'quantity': 0,
                'price': str(product.current_price),
                'name': product.name,
            }
        
        if override_quantity:
            self.cart[product_id]['quantity'] = quantity
        else:
            self.cart[product_id]['quantity'] += quantity
        
        self.save()

    def save(self):
        """
        Помечаем сессию как измененную, чтобы убедиться, что она сохранена
        """
        self.session.modified = True

    def remove(self, product):
        """
        Удалить товар из корзины
        """
        product_id = str(product.id)
        if product_id in self.cart:
            del self.cart[product_id]
            self.save()

    def __iter__(self):
        """
        Проходим по товарам корзины без объектов Product (для сериализации)
        """
        for item in self.cart.values():
            # Создаем копию элемента, чтобы не изменять оригинальные данные
            item_copy = item.copy()
            item_copy['price'] = float(Decimal(item_copy['price']))
            item_copy['total_price'] = float(Decimal(item_copy['price']) * item_copy['quantity'])
            yield item_copy

    def get_items_with_products(self):
        """
        Возвращает товары корзины с объектами Product
        """
        product_ids = self.cart.keys()
        products = Product.objects.filter(id__in=product_ids)
        
        # Создаем словарь для быстрого поиска товаров
        products_dict = {str(product.id): product for product in products}
        
        items = []
        for product_id, cart_item in self.cart.items():
            if product_id in products_dict:
                product = products_dict[product_id]
                item = {
                    'product': product,
                    'quantity': cart_item['quantity'],
                    'price': float(Decimal(cart_item['price'])),
                    'total_price': float(Decimal(cart_item['price']) * cart_item['quantity']),
                    'name': cart_item['name']
                }
                items.append(item)
        
        return items

    def __len__(self):
        """
        Возвращает общее количество товаров в корзине
        """
        return sum(item['quantity'] for item in self.cart.values())

    def get_total_price(self):
        """
        Возвращает общую стоимость товаров в корзине
        """
        return float(sum(Decimal(item['price']) * item['quantity'] for item in self.cart.values()))

    def clear(self):
        """
        Очистить корзину
        """
        del self.session[settings.CART_SESSION_ID]
        self.save()

    def get_cart_items_count(self):
        """
        Возвращает количество позиций в корзине
        """
        return len(self.cart)

    def get_cart_summary(self):
        """
        Возвращает краткую информацию о корзине
        """
        return {
            'items_count': self.get_cart_items_count(),
            'total_quantity': len(self),
            'total_price': self.get_total_price()
        }
