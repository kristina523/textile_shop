# Инструкция по созданию репозитория на GitHub

## Шаги для создания репозитория на GitHub:

### 1. Перейдите на GitHub
- Откройте https://github.com в браузере
- Войдите в свой аккаунт (или создайте новый)

### 2. Создайте новый репозиторий
- Нажмите зеленую кнопку "New" или "+" в правом верхнем углу
- Выберите "New repository"

### 3. Заполните данные репозитория
- **Repository name**: `django-textile-shop` (или любое другое название)
- **Description**: `Django textile shop project with MySQL support`
- **Visibility**: 
  - ✅ **Public** (если хотите, чтобы код был открытым)
  - ❌ **Private** (если хотите приватный репозиторий)
- **Initialize this repository with**:
  - ❌ НЕ ставьте галочки (мы уже создали локальный репозиторий)

### 4. Нажмите "Create repository"

### 5. Скопируйте URL репозитория
После создания GitHub покажет команды. Скопируйте URL вида:
```
https://github.com/yourusername/django-textile-shop.git
```

### 6. Подключите локальный репозиторий к GitHub
Выполните команды в терминале (замените URL на ваш):

```bash
git remote add origin https://github.com/yourusername/django-textile-shop.git
git branch -M main
git push -u origin main
```

## Альтернативный способ через GitHub CLI (если установлен):
```bash
gh repo create django-textile-shop --public --source=. --remote=origin --push
```

## После создания репозитория:
1. Скопируйте URL репозитория
2. Выполните команды подключения в терминале
3. Код будет загружен на GitHub
4. Теперь можно клонировать проект на PythonAnywhere
