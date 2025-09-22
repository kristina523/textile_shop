#!/usr/bin/env python
"""
Скрипт для создания администратора
"""
import os
import sys
import django

# Добавляем путь к проекту
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Настройка Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'textile_shop.settings')
django.setup()

from django.contrib.auth.models import User
from django.core.management.utils import get_random_secret_key

def create_admin():
    """Создание администратора"""
    username = input("Введите имя пользователя для администратора (по умолчанию: admin): ").strip() or "admin"
    email = input("Введите email (по умолчанию: admin@example.com): ").strip() or "admin@example.com"
    
    # Проверяем, существует ли пользователь
    if User.objects.filter(username=username).exists():
        print(f"Пользователь '{username}' уже существует!")
        choice = input("Хотите сделать его администратором? (y/n): ").strip().lower()
        if choice == 'y':
            user = User.objects.get(username=username)
            user.is_staff = True
            user.is_superuser = True
            user.save()
            print(f"Пользователь '{username}' теперь администратор!")
        return
    
    password = input("Введите пароль: ").strip()
    if not password:
        password = get_random_secret_key()[:12]  # Генерируем случайный пароль
        print(f"Сгенерирован случайный пароль: {password}")
    
    # Создаем пользователя
    user = User.objects.create_user(
        username=username,
        email=email,
        password=password,
        is_staff=True,
        is_superuser=True,
        first_name="Администратор"
    )
    
    print(f"Администратор '{username}' успешно создан!")
    print(f"Email: {email}")
    print(f"Пароль: {password}")
    print("\nТеперь вы можете войти в систему и получить доступ к админ-панели.")

if __name__ == "__main__":
    create_admin()
