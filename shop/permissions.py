"""
Декораторы для проверки прав доступа
"""
from functools import wraps
from django.shortcuts import redirect
from django.contrib import messages


def admin_required(view_func):
    """
    Декоратор для проверки прав администратора.
    Пользователь должен быть аутентифицирован и иметь права администратора (is_staff=True).
    """
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            messages.error(request, 'Для доступа к этой странице необходимо войти в систему')
            return redirect('shop:login')
        
        if not request.user.is_staff:
            messages.error(request, 'У вас нет прав доступа к админ-панели')
            return redirect('shop:home')
        
        return view_func(request, *args, **kwargs)
    return wrapper


def superuser_required(view_func):
    """
    Декоратор для проверки прав суперпользователя.
    Пользователь должен быть аутентифицирован и быть суперпользователем (is_superuser=True).
    """
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            messages.error(request, 'Для доступа к этой странице необходимо войти в систему')
            return redirect('shop:login')
        
        if not request.user.is_superuser:
            messages.error(request, 'У вас нет прав суперпользователя')
            return redirect('shop:home')
        
        return view_func(request, *args, **kwargs)
    return wrapper
