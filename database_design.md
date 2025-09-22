# Логическая модель данных для интернет-магазина "Домашний текстиль"

## ER-диаграмма связей между сущностями

```
Пользователи (Users)
    |
    | 1:N
    |
Заказы (Orders) ---- N:M ---- Товары (Products)
    |                           |
    | 1:N                      | N:1
    |                           |
Позиции заказа (OrderItems)   Категории (Categories)
    |                           |
    |                           | 1:N
    |                           |
    |                      Подкатегории (Subcategories)
    |
    | N:1
    |
Товары (Products) ---- N:M ---- Отзывы (Reviews)
    |                           |
    | 1:N                      | N:1
    |                           |
Изображения товаров (ProductImages)  Пользователи (Users)

Склад (Warehouse)
    |
    | 1:N
    |
Остатки товаров (ProductStock)
    |
    | N:1
    |
Товары (Products)
```

## Сущности и их атрибуты

### 1. Пользователи (Users)
- **PK**: user_id (INTEGER, AUTO_INCREMENT)
- **Атрибуты**:
  - username (VARCHAR(150), UNIQUE, NOT NULL)
  - email (VARCHAR(254), UNIQUE, NOT NULL)
  - password_hash (VARCHAR(255), NOT NULL)
  - first_name (VARCHAR(150))
  - last_name (VARCHAR(150))
  - phone (VARCHAR(20))
  - address (TEXT)
  - is_active (BOOLEAN, DEFAULT TRUE)
  - is_staff (BOOLEAN, DEFAULT FALSE)
  - date_joined (TIMESTAMP, DEFAULT NOW())
  - last_login (TIMESTAMP)

### 2. Категории (Categories)
- **PK**: category_id (INTEGER, AUTO_INCREMENT)
- **Атрибуты**:
  - name (VARCHAR(100), NOT NULL)
  - description (TEXT)
  - slug (VARCHAR(100), UNIQUE, NOT NULL)
  - image (VARCHAR(255))
  - is_active (BOOLEAN, DEFAULT TRUE)
  - created_at (TIMESTAMP, DEFAULT NOW())
  - updated_at (TIMESTAMP, DEFAULT NOW())

### 3. Подкатегории (Subcategories)
- **PK**: subcategory_id (INTEGER, AUTO_INCREMENT)
- **FK**: category_id (INTEGER, REFERENCES Categories(category_id))
- **Атрибуты**:
  - name (VARCHAR(100), NOT NULL)
  - description (TEXT)
  - slug (VARCHAR(100), UNIQUE, NOT NULL)
  - image (VARCHAR(255))
  - is_active (BOOLEAN, DEFAULT TRUE)
  - created_at (TIMESTAMP, DEFAULT NOW())
  - updated_at (TIMESTAMP, DEFAULT NOW())

### 4. Товары (Products)
- **PK**: product_id (INTEGER, AUTO_INCREMENT)
- **FK**: subcategory_id (INTEGER, REFERENCES Subcategories(subcategory_id))
- **Атрибуты**:
  - name (VARCHAR(200), NOT NULL)
  - description (TEXT)
  - short_description (VARCHAR(500))
  - sku (VARCHAR(50), UNIQUE, NOT NULL)
  - price (DECIMAL(10,2), NOT NULL)
  - discount_price (DECIMAL(10,2))
  - material (VARCHAR(100))
  - color (VARCHAR(50))
  - size (VARCHAR(50))
  - weight (DECIMAL(8,2))
  - dimensions (VARCHAR(100))
  - is_active (BOOLEAN, DEFAULT TRUE)
  - is_featured (BOOLEAN, DEFAULT FALSE)
  - rating (DECIMAL(3,2), DEFAULT 0.00)
  - review_count (INTEGER, DEFAULT 0)
  - created_at (TIMESTAMP, DEFAULT NOW())
  - updated_at (TIMESTAMP, DEFAULT NOW())

### 5. Изображения товаров (ProductImages)
- **PK**: image_id (INTEGER, AUTO_INCREMENT)
- **FK**: product_id (INTEGER, REFERENCES Products(product_id))
- **Атрибуты**:
  - image_url (VARCHAR(255), NOT NULL)
  - alt_text (VARCHAR(200))
  - is_primary (BOOLEAN, DEFAULT FALSE)
  - sort_order (INTEGER, DEFAULT 0)
  - created_at (TIMESTAMP, DEFAULT NOW())

### 6. Заказы (Orders)
- **PK**: order_id (INTEGER, AUTO_INCREMENT)
- **FK**: user_id (INTEGER, REFERENCES Users(user_id))
- **Атрибуты**:
  - order_number (VARCHAR(20), UNIQUE, NOT NULL)
  - status (VARCHAR(20), DEFAULT 'pending')
  - total_amount (DECIMAL(10,2), NOT NULL)
  - shipping_cost (DECIMAL(10,2), DEFAULT 0.00)
  - discount_amount (DECIMAL(10,2), DEFAULT 0.00)
  - payment_method (VARCHAR(50))
  - payment_status (VARCHAR(20), DEFAULT 'pending')
  - shipping_address (TEXT, NOT NULL)
  - billing_address (TEXT)
  - notes (TEXT)
  - created_at (TIMESTAMP, DEFAULT NOW())
  - updated_at (TIMESTAMP, DEFAULT NOW())

### 7. Позиции заказа (OrderItems)
- **PK**: item_id (INTEGER, AUTO_INCREMENT)
- **FK**: order_id (INTEGER, REFERENCES Orders(order_id))
- **FK**: product_id (INTEGER, REFERENCES Products(product_id))
- **Атрибуты**:
  - quantity (INTEGER, NOT NULL)
  - unit_price (DECIMAL(10,2), NOT NULL)
  - total_price (DECIMAL(10,2), NOT NULL)

### 8. Отзывы (Reviews)
- **PK**: review_id (INTEGER, AUTO_INCREMENT)
- **FK**: user_id (INTEGER, REFERENCES Users(user_id))
- **FK**: product_id (INTEGER, REFERENCES Products(product_id))
- **Атрибуты**:
  - rating (INTEGER, NOT NULL, CHECK (rating >= 1 AND rating <= 5))
  - title (VARCHAR(200))
  - comment (TEXT)
  - is_verified (BOOLEAN, DEFAULT FALSE)
  - is_approved (BOOLEAN, DEFAULT TRUE)
  - created_at (TIMESTAMP, DEFAULT NOW())
  - updated_at (TIMESTAMP, DEFAULT NOW())

### 9. Склад (Warehouse)
- **PK**: warehouse_id (INTEGER, AUTO_INCREMENT)
- **Атрибуты**:
  - name (VARCHAR(100), NOT NULL)
  - address (TEXT, NOT NULL)
  - phone (VARCHAR(20))
  - email (VARCHAR(254))
  - is_active (BOOLEAN, DEFAULT TRUE)
  - created_at (TIMESTAMP, DEFAULT NOW())

### 10. Остатки товаров (ProductStock)
- **PK**: stock_id (INTEGER, AUTO_INCREMENT)
- **FK**: product_id (INTEGER, REFERENCES Products(product_id))
- **FK**: warehouse_id (INTEGER, REFERENCES Warehouse(warehouse_id))
- **Атрибуты**:
  - quantity (INTEGER, NOT NULL, DEFAULT 0)
  - reserved_quantity (INTEGER, DEFAULT 0)
  - min_stock_level (INTEGER, DEFAULT 0)
  - last_updated (TIMESTAMP, DEFAULT NOW())

## Связи между сущностями

1. **Users → Orders** (1:N) - Один пользователь может иметь много заказов
2. **Orders → OrderItems** (1:N) - Один заказ содержит много позиций
3. **Products → OrderItems** (1:N) - Один товар может быть в разных заказах
4. **Categories → Subcategories** (1:N) - Одна категория содержит много подкатегорий
5. **Subcategories → Products** (1:N) - Одна подкатегория содержит много товаров
6. **Products → ProductImages** (1:N) - Один товар может иметь много изображений
7. **Users → Reviews** (1:N) - Один пользователь может оставить много отзывов
8. **Products → Reviews** (1:N) - Один товар может иметь много отзывов
9. **Products → ProductStock** (1:N) - Один товар может быть на разных складах
10. **Warehouse → ProductStock** (1:N) - Один склад содержит остатки разных товаров
