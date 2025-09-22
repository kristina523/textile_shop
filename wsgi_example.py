# WSGI конфигурация для PythonAnywhere
# Этот файл должен быть настроен в разделе Web apps > Code > WSGI configuration file

import os
import sys

# Добавляем путь к проекту
path = '/home/yourusername/shop_project'  # Замените на ваш путь
if path not in sys.path:
    sys.path.append(path)

# Устанавливаем переменную окружения для Django
os.environ['DJANGO_SETTINGS_MODULE'] = 'textile_shop.settings'

# Импортируем WSGI приложение Django
from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
