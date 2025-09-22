#!/bin/bash
# Скрипт для автоматического развертывания на PythonAnywhere

echo "Начинаем развертывание Django проекта на PythonAnywhere..."

# Проверяем наличие виртуального окружения
if [ ! -d "venv" ]; then
    echo "Создаем виртуальное окружение..."
    python3 -m venv venv
fi

# Активируем виртуальное окружение
echo "Активируем виртуальное окружение..."
source venv/bin/activate

# Устанавливаем зависимости
echo "Устанавливаем зависимости..."
pip install -r requirements.txt

# Выполняем миграции
echo "Выполняем миграции базы данных..."
python manage.py migrate

# Собираем статические файлы
echo "Собираем статические файлы..."
python manage.py collectstatic --noinput

# Создаем суперпользователя (если нужно)
echo "Создание суперпользователя..."
echo "Выполните команду: python manage.py createsuperuser"

echo "Развертывание завершено!"
echo "Не забудьте:"
echo "1. Настроить переменные окружения в settings.py"
echo "2. Обновить ALLOWED_HOSTS"
echo "3. Перезагрузить сайт через кнопку Reload"
