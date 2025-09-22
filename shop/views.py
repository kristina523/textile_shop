from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.db.models import Q
from django.contrib.auth.forms import UserCreationForm
from django.core.paginator import Paginator
from .models import Category, Subcategory, Product, Review, Order, OrderItem
from .forms import ProductForm, CategoryForm, SubcategoryForm, ReviewForm, ProductSearchForm, CartAddProductForm, OrderCreateForm, UserRegistrationForm, UserLoginForm
from .cart import Cart
from .permissions import admin_required

def home(request):
    """Главная страница"""
    featured_products = Product.objects.filter(is_featured=True, is_active=True)[:6]
    categories = Category.objects.filter(is_active=True)
    
    context = {
        'title_name': 'Главная - Домашний текстиль и постельное белье',
        'featured_products': featured_products,
        'categories': categories,
    }
    return render(request, 'shop/home.html', context)

def about(request):
    """О компании"""
    context = {
        'title_name': 'О компании - Домашний текстиль и постельное белье',
    }
    return render(request, 'shop/about.html', context)

def products(request):
    """Продукция"""
    products_list = Product.objects.filter(is_active=True).select_related('subcategory__category')
    categories = Category.objects.filter(is_active=True)
    
    # Поиск и фильтрация
    search_form = ProductSearchForm(request.GET)
    if search_form.is_valid():
        search = search_form.cleaned_data.get('search')
        category = search_form.cleaned_data.get('category')
        min_price = search_form.cleaned_data.get('min_price')
        max_price = search_form.cleaned_data.get('max_price')
        
        if search:
            products_list = products_list.filter(
                Q(name__icontains=search) | 
                Q(description__icontains=search) |
                Q(sku__icontains=search)
            )
        
        if category:
            products_list = products_list.filter(subcategory__category=category)
        
        if min_price:
            products_list = products_list.filter(price__gte=min_price)
        
        if max_price:
            products_list = products_list.filter(price__lte=max_price)
    
    # Пагинация
    from django.core.paginator import Paginator
    paginator = Paginator(products_list, 12)
    page_number = request.GET.get('page')
    products = paginator.get_page(page_number)
    
    context = {
        'title_name': 'Продукция - Домашний текстиль и постельное белье',
        'products': products,
        'categories': categories,
        'search_form': search_form,
    }
    return render(request, 'shop/products.html', context)

def product_detail(request, product_id):
    """Детальная страница товара"""
    product = get_object_or_404(Product, id=product_id, is_active=True)
    reviews = Review.objects.filter(product=product, is_active=True).order_by('-created_at')
    
    # Форма для добавления отзыва
    review_form = ReviewForm()
    
    # Форма для добавления в корзину
    cart_product_form = CartAddProductForm()
    
    if request.method == 'POST':
        if request.user.is_authenticated:
            review_form = ReviewForm(request.POST)
            if review_form.is_valid():
                review = review_form.save(commit=False)
                review.product = product
                review.user = request.user
                review.save()
                messages.success(request, 'Отзыв добавлен!')
                return redirect('shop:product_detail', product_id=product.id)
        else:
            messages.error(request, 'Для добавления отзыва необходимо войти в систему')
    
    context = {
        'title_name': f'{product.name} - Домашний текстиль и постельное белье',
        'product': product,
        'reviews': reviews,
        'review_form': review_form,
        'cart_product_form': cart_product_form,
    }
    return render(request, 'shop/product_detail.html', context)

def categories(request):
    """Категории"""
    categories = Category.objects.filter(is_active=True).prefetch_related('subcategories')
    
    context = {
        'title_name': 'Категории - Домашний текстиль и постельное белье',
        'categories': categories,
    }
    return render(request, 'shop/categories.html', context)

def catalog(request):
    """Каталог товаров"""
    products_list = Product.objects.filter(is_active=True).select_related('subcategory__category')
    categories = Category.objects.filter(is_active=True)
    
    # Фильтрация по категории
    category_id = request.GET.get('category')
    if category_id:
        products_list = products_list.filter(subcategory__category_id=category_id)
    
    # Сортировка
    sort_by = request.GET.get('sort', 'name')
    if sort_by == 'price_asc':
        products_list = products_list.order_by('price')
    elif sort_by == 'price_desc':
        products_list = products_list.order_by('-price')
    elif sort_by == 'rating':
        products_list = products_list.order_by('-rating')
    else:
        products_list = products_list.order_by('name')
    
    # Пагинация
    from django.core.paginator import Paginator
    paginator = Paginator(products_list, 20)
    page_number = request.GET.get('page')
    products = paginator.get_page(page_number)
    
    context = {
        'title_name': 'Каталог - Домашний текстиль и постельное белье',
        'products': products,
        'categories': categories,
        'current_category': category_id,
        'sort_by': sort_by,
    }
    return render(request, 'shop/catalog.html', context)

def contacts(request):
    """Контакты"""
    context = {
        'title_name': 'Контакты - Домашний текстиль и постельное белье',
    }
    return render(request, 'shop/contacts.html', context)

def map_page(request):
    """Карта"""
    context = {
        'title_name': 'Карта - Домашний текстиль и постельное белье',
    }
    return render(request, 'shop/map.html', context)

def delivery(request):
    """Доставка"""
    context = {
        'title_name': 'Доставка - Домашний текстиль и постельное белье',
    }
    return render(request, 'shop/delivery.html', context)

def payment(request):
    """Оплата"""
    context = {
        'title_name': 'Оплата - Домашний текстиль и постельное белье',
    }
    return render(request, 'shop/payment.html', context)

def returns(request):
    """Возврат"""
    context = {
        'title_name': 'Возврат - Домашний текстиль и постельное белье',
    }
    return render(request, 'shop/returns.html', context)

def news(request):
    """Новости"""
    context = {
        'title_name': 'Новости - Домашний текстиль и постельное белье',
    }
    return render(request, 'shop/news.html', context)

# Административные функции (удалены дублированные - используются функции ниже)

# Аутентификация
def user_login(request):
    """Вход в систему"""
    if request.user.is_authenticated:
        return redirect('shop:home')
    
    if request.method == 'POST':
        form = UserLoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Добро пожаловать, {user.first_name or user.username}!')
                next_page = request.GET.get('next', 'shop:home')
                return redirect(next_page)
            else:
                messages.error(request, 'Неверное имя пользователя или пароль')
    else:
        form = UserLoginForm()
    
    context = {
        'title_name': 'Вход в систему',
        'form': form,
    }
    return render(request, 'shop/login.html', context)

def user_register(request):
    """Регистрация"""
    if request.user.is_authenticated:
        return redirect('shop:home')
    
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'Аккаунт создан для {username}!')
            login(request, user)
            return redirect('shop:home')
    else:
        form = UserRegistrationForm()
    
    context = {
        'title_name': 'Регистрация',
        'form': form,
    }
    return render(request, 'shop/register.html', context)

def user_logout(request):
    """Выход из системы"""
    logout(request)
    messages.info(request, 'Вы вышли из системы')
    return redirect('shop:home')

# Корзина
def cart_detail(request):
    """Детальная страница корзины"""
    cart = Cart(request)
    
    # Обновление количества товаров
    if request.method == 'POST':
        cart_items = cart.get_items_with_products()
        for item in cart_items:
            product_id = str(item['product'].id)
            if product_id in request.POST:
                try:
                    quantity = int(request.POST[product_id])
                    if quantity > 0:
                        cart.add(item['product'], quantity=quantity, override_quantity=True)
                    else:
                        cart.remove(item['product'])
                except (ValueError, TypeError):
                    pass
        messages.success(request, 'Корзина обновлена')
        return redirect('shop:cart_detail')
    
    context = {
        'title_name': 'Корзина',
        'cart': cart,
        'cart_items': cart.get_items_with_products(),
    }
    return render(request, 'shop/cart.html', context)

@require_POST
def cart_add(request, product_id):
    """Добавление товара в корзину"""
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id, is_active=True)
    form = CartAddProductForm(request.POST)
    
    if form.is_valid():
        cd = form.cleaned_data
        cart.add(product=product, quantity=cd['quantity'], override_quantity=cd['override'])
        messages.success(request, f'Товар "{product.name}" добавлен в корзину')
        
        # Если запрос через AJAX, возвращаем JSON
        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return JsonResponse({
                'success': True,
                'message': f'Товар "{product.name}" добавлен в корзину',
                'cart_summary': cart.get_cart_summary()
            })
    
    # Если запрос через AJAX, возвращаем JSON с ошибкой
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({
            'success': False,
            'message': 'Ошибка при добавлении товара в корзину'
        })
    
    return redirect('shop:product_detail', product_id=product_id)

@require_POST
def cart_remove(request, product_id):
    """Удаление товара из корзины"""
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.remove(product)
    messages.success(request, f'Товар "{product.name}" удален из корзины')
    
    # Если запрос через AJAX, возвращаем JSON
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({
            'success': True,
            'message': f'Товар "{product.name}" удален из корзины',
            'cart_summary': cart.get_cart_summary()
        })
    
    return redirect('shop:cart_detail')

def cart_clear(request):
    """Очистка корзины"""
    cart = Cart(request)
    cart.clear()
    messages.info(request, 'Корзина очищена')
    return redirect('shop:cart_detail')

def cart_summary(request):
    """Получение краткой информации о корзине (для AJAX)"""
    cart = Cart(request)
    return JsonResponse(cart.get_cart_summary())

# Заказы
@login_required
def order_create(request):
    """Создание заказа"""
    cart = Cart(request)
    
    if request.method == 'POST':
        form = OrderCreateForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            order.user = request.user
            order.save()
            
            cart_items = cart.get_items_with_products()
            for item in cart_items:
                OrderItem.objects.create(
                    order=order,
                    product=item['product'],
                    price=item['price'],
                    quantity=item['quantity']
                )
            
            cart.clear()
            messages.success(request, 'Заказ успешно создан!')
            return redirect('shop:order_detail', order_id=order.id)
    else:
        form = OrderCreateForm()
    
    context = {
        'title_name': 'Оформление заказа',
        'cart': cart,
        'cart_items': cart.get_items_with_products(),
        'form': form,
    }
    return render(request, 'shop/order_create.html', context)

@login_required
def order_detail(request, order_id):
    """Детальная страница заказа"""
    order = get_object_or_404(Order, id=order_id, user=request.user)
    context = {
        'title_name': f'Заказ #{order.id}',
        'order': order,
    }
    return render(request, 'shop/order_detail.html', context)

@login_required
def user_orders(request):
    """Список заказов пользователя"""
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    context = {
        'title_name': 'Мои заказы',
        'orders': orders,
    }
    return render(request, 'shop/user_orders.html', context)

# Админ-панель для управления товарами
@admin_required
def admin_dashboard(request):
    """Админ-панель - главная страница"""
    # Статистика
    total_products = Product.objects.count()
    active_products = Product.objects.filter(is_active=True).count()
    total_categories = Category.objects.count()
    total_orders = Order.objects.count()
    pending_orders = Order.objects.filter(status='pending').count()
    
    # Последние заказы
    recent_orders = Order.objects.order_by('-created_at')[:5]
    
    # Популярные товары
    popular_products = Product.objects.filter(is_active=True).order_by('-rating')[:5]
    
    context = {
        'title_name': 'Админ-панель',
        'total_products': total_products,
        'active_products': active_products,
        'total_categories': total_categories,
        'total_orders': total_orders,
        'pending_orders': pending_orders,
        'recent_orders': recent_orders,
        'popular_products': popular_products,
    }
    return render(request, 'shop/admin_dashboard.html', context)

@admin_required
def admin_products(request):
    """Список товаров для админа"""
    products = Product.objects.all().order_by('-created_at')
    
    # Фильтрация
    search_query = request.GET.get('search', '')
    category_filter = request.GET.get('category', '')
    status_filter = request.GET.get('status', '')
    
    if search_query:
        products = products.filter(
            Q(name__icontains=search_query) |
            Q(sku__icontains=search_query) |
            Q(description__icontains=search_query)
        )
    
    if category_filter:
        products = products.filter(subcategory__category_id=category_filter)
    
    if status_filter == 'active':
        products = products.filter(is_active=True)
    elif status_filter == 'inactive':
        products = products.filter(is_active=False)
    
    # Пагинация
    paginator = Paginator(products, 20)
    page_number = request.GET.get('page')
    products = paginator.get_page(page_number)
    
    categories = Category.objects.filter(is_active=True)
    
    context = {
        'title_name': 'Управление товарами',
        'products': products,
        'categories': categories,
        'search_query': search_query,
        'category_filter': category_filter,
        'status_filter': status_filter,
    }
    return render(request, 'shop/admin_products.html', context)

@admin_required
def admin_add_product(request):
    """Добавление нового товара"""
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save()
            messages.success(request, f'Товар "{product.name}" успешно добавлен!')
            return redirect('shop:admin_products')
    else:
        form = ProductForm()
    
    context = {
        'title_name': 'Добавить товар',
        'form': form,
    }
    return render(request, 'shop/admin_add_product.html', context)

@admin_required
def admin_edit_product(request, product_id):
    """Редактирование товара"""
    product = get_object_or_404(Product, id=product_id)
    
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            messages.success(request, f'Товар "{product.name}" успешно обновлен!')
            return redirect('shop:admin_products')
    else:
        form = ProductForm(instance=product)
    
    context = {
        'title_name': f'Редактировать товар: {product.name}',
        'form': form,
        'product': product,
    }
    return render(request, 'shop/admin_edit_product.html', context)

@admin_required
def admin_delete_product(request, product_id):
    """Удаление товара"""
    product = get_object_or_404(Product, id=product_id)
    
    if request.method == 'POST':
        product_name = product.name
        product.delete()
        messages.success(request, f'Товар "{product_name}" успешно удален!')
        return redirect('shop:admin_products')
    
    context = {
        'title_name': f'Удалить товар: {product.name}',
        'product': product,
    }
    return render(request, 'shop/admin_delete_product.html', context)

@admin_required
def admin_categories(request):
    """Управление категориями"""
    categories = Category.objects.all().order_by('sort_order', 'name')
    
    if request.method == 'POST':
        form = CategoryForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Категория успешно добавлена!')
            return redirect('shop:admin_categories')
    else:
        form = CategoryForm()
    
    context = {
        'title_name': 'Управление категориями',
        'categories': categories,
        'form': form,
    }
    return render(request, 'shop/admin_categories.html', context)

@admin_required
def admin_orders(request):
    """Управление заказами"""
    orders = Order.objects.all().order_by('-created_at')
    
    # Фильтрация
    status_filter = request.GET.get('status', '')
    if status_filter:
        orders = orders.filter(status=status_filter)
    
    # Пагинация
    paginator = Paginator(orders, 20)
    page_number = request.GET.get('page')
    orders = paginator.get_page(page_number)
    
    context = {
        'title_name': 'Управление заказами',
        'orders': orders,
        'status_filter': status_filter,
        'status_choices': Order.STATUS_CHOICES,
    }
    return render(request, 'shop/admin_orders.html', context)

@admin_required
def admin_order_detail(request, order_id):
    """Детальная страница заказа для админа"""
    order = get_object_or_404(Order, id=order_id)
    
    if request.method == 'POST':
        new_status = request.POST.get('status')
        if new_status in dict(Order.STATUS_CHOICES):
            order.status = new_status
            order.save()
            messages.success(request, f'Статус заказа изменен на "{order.get_status_display()}"')
            return redirect('shop:admin_order_detail', order_id=order.id)
    
    context = {
        'title_name': f'Заказ #{order.id}',
        'order': order,
        'status_choices': Order.STATUS_CHOICES,
    }
    return render(request, 'shop/admin_order_detail.html', context)