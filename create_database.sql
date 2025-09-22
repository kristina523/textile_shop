-- SQL скрипт для создания базы данных PostgreSQL
-- Интернет-магазин "Домашний текстиль и постельное белье"

-- Создание базы данных
CREATE DATABASE textile_shop_db;

-- Подключение к базе данных
\c textile_shop_db;

-- Создание пользователя (если нужно)
-- CREATE USER textile_user WITH PASSWORD 'textile_password';
-- GRANT ALL PRIVILEGES ON DATABASE textile_shop_db TO textile_user;

-- Создание таблиц (будут созданы Django миграциями)

-- Основные таблицы:
-- 1. users - пользователи системы
-- 2. categories - категории товаров
-- 3. subcategories - подкатегории товаров
-- 4. products - товары
-- 5. product_images - изображения товаров
-- 6. orders - заказы
-- 7. order_items - позиции заказов
-- 8. reviews - отзывы
-- 9. warehouses - склады
-- 10. product_stock - остатки товаров на складах

-- Индексы для оптимизации производительности
-- (будут созданы Django миграциями)

-- Примеры запросов для тестирования:

-- Получение всех активных товаров с их категориями
/*
SELECT 
    p.name as product_name,
    p.price,
    p.current_price,
    c.name as category_name,
    sc.name as subcategory_name
FROM products p
JOIN subcategories sc ON p.subcategory_id = sc.id
JOIN categories c ON sc.category_id = c.id
WHERE p.is_active = true
ORDER BY p.created_at DESC;
*/

-- Получение заказов пользователя с позициями
/*
SELECT 
    o.order_number,
    o.status,
    o.total_amount,
    o.created_at,
    oi.product_id,
    oi.quantity,
    oi.unit_price,
    oi.total_price
FROM orders o
JOIN order_items oi ON o.id = oi.order_id
WHERE o.user_id = 1
ORDER BY o.created_at DESC;
*/

-- Получение рейтинга товаров
/*
SELECT 
    p.name,
    p.rating,
    p.review_count,
    COUNT(r.id) as total_reviews,
    AVG(r.rating) as avg_rating
FROM products p
LEFT JOIN reviews r ON p.id = r.product_id
WHERE p.is_active = true
GROUP BY p.id, p.name, p.rating, p.review_count
ORDER BY avg_rating DESC;
*/

-- Проверка остатков на складе
/*
SELECT 
    p.name as product_name,
    w.name as warehouse_name,
    ps.quantity,
    ps.reserved_quantity,
    ps.available_quantity,
    ps.min_stock_level,
    ps.is_low_stock
FROM product_stock ps
JOIN products p ON ps.product_id = p.id
JOIN warehouses w ON ps.warehouse_id = w.id
WHERE ps.quantity > 0
ORDER BY ps.available_quantity ASC;
*/
