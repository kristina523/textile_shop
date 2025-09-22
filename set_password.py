import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'textile_shop.settings')
django.setup()

from django.contrib.auth.models import User

# Установить пароль для admin2
try:
    u = User.objects.get(username='admin2')
    u.set_password('admin123')
    u.save()
    print('Password set to admin123 for admin2')
except User.DoesNotExist:
    print('User admin2 not found')

# Также попробуем установить пароль для admin
try:
    u = User.objects.get(username='admin')
    u.set_password('admin123')
    u.save()
    print('Password set to admin123 for admin')
except User.DoesNotExist:
    print('User admin not found')

