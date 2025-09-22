// Основные функции для работы с корзиной
document.addEventListener('DOMContentLoaded', function() {
    // Обновление счетчика корзины
    updateCartCounter();
    
    // Обработка форм добавления в корзину
    const addToCartForms = document.querySelectorAll('.add-to-cart-form');
    addToCartForms.forEach(form => {
        form.addEventListener('submit', function(e) {
            e.preventDefault();
            addToCart(this);
        });
    });
    
    // Обработка кнопок удаления из корзины
    const removeFromCartButtons = document.querySelectorAll('.remove-from-cart');
    removeFromCartButtons.forEach(button => {
        button.addEventListener('click', function(e) {
            e.preventDefault();
            removeFromCart(this);
        });
    });
});

// Функция добавления товара в корзину
function addToCart(form) {
    const formData = new FormData(form);
    formData.append('X-Requested-With', 'XMLHttpRequest');
    
    fetch(form.action, {
        method: 'POST',
        body: formData,
        headers: {
            'X-CSRFToken': formData.get('csrfmiddlewaretoken')
        }
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            showNotification(data.message, 'success');
            updateCartCounter(data.cart_summary);
        } else {
            showNotification(data.message, 'error');
        }
    })
    .catch(error => {
        console.error('Error:', error);
        showNotification('Ошибка при добавлении товара в корзину', 'error');
    });
}

// Функция удаления товара из корзины
function removeFromCart(button) {
    const productId = button.dataset.productId;
    const formData = new FormData();
    formData.append('X-Requested-With', 'XMLHttpRequest');
    
    fetch(`/cart/remove/${productId}/`, {
        method: 'POST',
        body: formData,
        headers: {
            'X-CSRFToken': document.querySelector('[name=csrfmiddlewaretoken]').value
        }
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            showNotification(data.message, 'success');
            updateCartCounter(data.cart_summary);
            // Перезагружаем страницу для обновления списка товаров
            setTimeout(() => {
                window.location.reload();
            }, 1000);
        } else {
            showNotification(data.message, 'error');
        }
    })
    .catch(error => {
        console.error('Error:', error);
        showNotification('Ошибка при удалении товара из корзины', 'error');
    });
}

// Функция показа уведомлений
function showNotification(message, type) {
    // Удаляем существующие уведомления
    const existingNotifications = document.querySelectorAll('.cart-notification');
    existingNotifications.forEach(notification => notification.remove());
    
    // Создаем новое уведомление
    const notification = document.createElement('div');
    notification.className = `alert alert-${type === 'success' ? 'success' : 'danger'} alert-dismissible fade show position-fixed cart-notification`;
    notification.style.cssText = 'top: 20px; right: 20px; z-index: 9999; min-width: 300px; max-width: 400px;';
    notification.innerHTML = `
        <div class="d-flex align-items-center">
            <i class="fas fa-${type === 'success' ? 'check-circle' : 'exclamation-triangle'} me-2"></i>
            <span>${message}</span>
            <button type="button" class="btn-close ms-auto" data-bs-dismiss="alert"></button>
        </div>
    `;
    
    document.body.appendChild(notification);
    
    // Автоматически скрываем через 4 секунды
    setTimeout(() => {
        if (notification.parentNode) {
            notification.remove();
        }
    }, 4000);
}

// Обновление счетчика корзины
function updateCartCounter(cartSummary) {
    const cartCounter = document.querySelector('.cart-counter');
    if (cartCounter) {
        if (cartSummary) {
            cartCounter.textContent = cartSummary.total_quantity;
        } else {
            // Получаем актуальную информацию о корзине
            fetch('/cart/summary/')
                .then(response => response.json())
                .then(data => {
                    cartCounter.textContent = data.total_quantity;
                })
                .catch(error => {
                    console.error('Error updating cart counter:', error);
                });
        }
    }
}

// Функция для обновления количества товаров в корзине
function updateCartQuantity(productId, quantity) {
    const formData = new FormData();
    formData.append(productId, quantity);
    formData.append('X-Requested-With', 'XMLHttpRequest');
    
    fetch('/cart/', {
        method: 'POST',
        body: formData,
        headers: {
            'X-CSRFToken': document.querySelector('[name=csrfmiddlewaretoken]').value
        }
    })
    .then(response => {
        if (response.ok) {
            window.location.reload();
        }
    })
    .catch(error => {
        console.error('Error:', error);
        showNotification('Ошибка при обновлении корзины', 'error');
    });
}

// Функция очистки корзины
function clearCart() {
    if (confirm('Вы уверены, что хотите очистить корзину?')) {
        fetch('/cart/clear/', {
            method: 'POST',
            headers: {
                'X-CSRFToken': document.querySelector('[name=csrfmiddlewaretoken]').value
            }
        })
        .then(response => {
            if (response.ok) {
                window.location.reload();
            }
        })
        .catch(error => {
            console.error('Error:', error);
            showNotification('Ошибка при очистке корзины', 'error');
        });
    }
}