// cart.js - Дополнительная интерактивность для корзины

class CartManager {
    constructor() {
        this.init();
    }

    init() {
        this.bindEvents();
        this.animateItems();
        this.setupQuantityControls();
        this.setupRemoveButtons();
        this.setupPromoCode();
    }

    bindEvents() {
        // Обработка изменения количества
        document.querySelectorAll('.quantity-input').forEach(input => {
            input.addEventListener('change', (e) => this.updateQuantity(e.target));
            input.addEventListener('input', (e) => this.debounceUpdate(e.target));
        });

        // Обработка кнопок увеличения/уменьшения
        document.querySelectorAll('.quantity-increase').forEach(btn => {
            btn.addEventListener('click', (e) => this.increaseQuantity(e.target));
        });

        document.querySelectorAll('.quantity-decrease').forEach(btn => {
            btn.addEventListener('click', (e) => this.decreaseQuantity(e.target));
        });

        // Обработка кнопок удаления
        document.querySelectorAll('.remove-item-btn').forEach(btn => {
            btn.addEventListener('click', (e) => this.showRemoveConfirmation(e.target));
        });

        // Обработка обновления корзины
        document.querySelector('.update-cart-btn')?.addEventListener('click', (e) => {
            this.showLoading(e.target);
        });

        // Обработка очистки корзины
        document.querySelector('.clear-cart-btn')?.addEventListener('click', (e) => {
            this.showClearConfirmation();
        });
    }

    animateItems() {
        const cartItems = document.querySelectorAll('.cart-item');
        cartItems.forEach((item, index) => {
            item.style.animationDelay = `${index * 0.1}s`;
            item.classList.add('animate-in');
        });
    }

    setupQuantityControls() {
        // Добавляем визуальную обратную связь при изменении количества
        document.querySelectorAll('.quantity-input').forEach(input => {
            input.addEventListener('focus', () => {
                input.parentElement.classList.add('focused');
            });
            
            input.addEventListener('blur', () => {
                input.parentElement.classList.remove('focused');
            });
        });
    }

    setupRemoveButtons() {
        // Добавляем эффект при наведении на кнопку удаления
        document.querySelectorAll('.remove-item-btn').forEach(btn => {
            btn.addEventListener('mouseenter', () => {
                btn.style.transform = 'scale(1.1)';
                btn.style.color = '#dc3545';
            });
            
            btn.addEventListener('mouseleave', () => {
                btn.style.transform = 'scale(1)';
                btn.style.color = '';
            });
        });
    }

    setupPromoCode() {
        const promoBtn = document.querySelector('.promo-btn');
        const promoInput = document.querySelector('.promo-input');
        
        if (promoBtn && promoInput) {
            promoBtn.addEventListener('click', () => this.applyPromoCode());
            
            promoInput.addEventListener('keypress', (e) => {
                if (e.key === 'Enter') {
                    this.applyPromoCode();
                }
            });
        }
    }

    increaseQuantity(button) {
        const productId = button.dataset.productId;
        const input = document.querySelector(`input[name="${productId}"]`);
        const currentValue = parseInt(input.value);
        
        if (currentValue < 99) {
            input.value = currentValue + 1;
            this.updateItemTotal(productId);
            this.showQuantityAnimation(input);
        }
    }

    decreaseQuantity(button) {
        const productId = button.dataset.productId;
        const input = document.querySelector(`input[name="${productId}"]`);
        const currentValue = parseInt(input.value);
        
        if (currentValue > 1) {
            input.value = currentValue - 1;
            this.updateItemTotal(productId);
            this.showQuantityAnimation(input);
        }
    }

    updateQuantity(input) {
        const productId = input.dataset.productId;
        const value = parseInt(input.value);
        
        if (value < 1) {
            input.value = 1;
        } else if (value > 99) {
            input.value = 99;
        }
        
        this.updateItemTotal(productId);
    }

    debounceUpdate(input) {
        clearTimeout(this.debounceTimer);
        this.debounceTimer = setTimeout(() => {
            this.updateQuantity(input);
        }, 300);
    }

    updateItemTotal(productId) {
        const input = document.querySelector(`input[name="${productId}"]`);
        const quantity = parseInt(input.value);
        const cartItem = document.querySelector(`[data-product-id="${productId}"]`);
        const unitPriceElement = cartItem.querySelector('.unit-price .price-value');
        const totalPriceElement = cartItem.querySelector('.total-price .price-value.total');
        
        if (unitPriceElement && totalPriceElement) {
            const unitPrice = parseFloat(unitPriceElement.textContent.replace(' ₽', '').replace(',', '.'));
            const totalPrice = unitPrice * quantity;
            totalPriceElement.textContent = totalPrice.toFixed(2) + ' ₽';
            
            // Анимация обновления цены
            totalPriceElement.style.transform = 'scale(1.1)';
            setTimeout(() => {
                totalPriceElement.style.transform = 'scale(1)';
            }, 200);
        }
    }

    showQuantityAnimation(input) {
        input.style.transform = 'scale(1.1)';
        input.style.backgroundColor = '#e3f2fd';
        
        setTimeout(() => {
            input.style.transform = 'scale(1)';
            input.style.backgroundColor = '';
        }, 200);
    }

    showRemoveConfirmation(button) {
        const productId = button.dataset.productId;
        const productName = button.closest('.cart-item').querySelector('.product-name').textContent.trim();
        
        // Создаем модальное окно подтверждения
        const modal = this.createModal(
            'Удаление товара',
            `Вы уверены, что хотите удалить "${productName}" из корзины?`,
            () => this.removeItem(productId)
        );
        
        document.body.appendChild(modal);
        this.showModal(modal);
    }

    showClearConfirmation() {
        const modal = this.createModal(
            'Очистка корзины',
            'Вы уверены, что хотите очистить всю корзину? Это действие нельзя отменить.',
            () => this.clearCart()
        );
        
        document.body.appendChild(modal);
        this.showModal(modal);
    }

    createModal(title, message, onConfirm) {
        const modal = document.createElement('div');
        modal.className = 'cart-modal-overlay';
        modal.innerHTML = `
            <div class="cart-modal">
                <div class="cart-modal-header">
                    <h3>${title}</h3>
                    <button class="cart-modal-close">&times;</button>
                </div>
                <div class="cart-modal-body">
                    <p>${message}</p>
                </div>
                <div class="cart-modal-footer">
                    <button class="btn btn-secondary cart-modal-cancel">Отмена</button>
                    <button class="btn btn-danger cart-modal-confirm">Подтвердить</button>
                </div>
            </div>
        `;
        
        // Обработчики событий
        modal.querySelector('.cart-modal-close').addEventListener('click', () => this.hideModal(modal));
        modal.querySelector('.cart-modal-cancel').addEventListener('click', () => this.hideModal(modal));
        modal.querySelector('.cart-modal-confirm').addEventListener('click', () => {
            onConfirm();
            this.hideModal(modal);
        });
        
        modal.addEventListener('click', (e) => {
            if (e.target === modal) {
                this.hideModal(modal);
            }
        });
        
        return modal;
    }

    showModal(modal) {
        modal.style.display = 'flex';
        setTimeout(() => {
            modal.classList.add('show');
        }, 10);
    }

    hideModal(modal) {
        modal.classList.remove('show');
        setTimeout(() => {
            modal.remove();
        }, 300);
    }

    removeItem(productId) {
        const cartItem = document.querySelector(`[data-product-id="${productId}"]`);
        
        // Анимация удаления
        cartItem.style.transform = 'translateX(-100%)';
        cartItem.style.opacity = '0';
        
        setTimeout(() => {
            window.location.href = `/cart/remove/${productId}/`;
        }, 300);
    }

    clearCart() {
        const cartItems = document.querySelectorAll('.cart-item');
        
        // Анимация очистки всех элементов
        cartItems.forEach((item, index) => {
            setTimeout(() => {
                item.style.transform = 'translateX(-100%)';
                item.style.opacity = '0';
            }, index * 100);
        });
        
        setTimeout(() => {
            window.location.href = '/cart/clear/';
        }, cartItems.length * 100 + 300);
    }

    applyPromoCode() {
        const promoInput = document.querySelector('.promo-input');
        const promoCode = promoInput.value.trim();
        
        if (!promoCode) {
            this.showNotification('Введите промокод', 'warning');
            return;
        }
        
        // Показываем загрузку
        const promoBtn = document.querySelector('.promo-btn');
        promoBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Проверка...';
        promoBtn.disabled = true;
        
        // Имитация проверки промокода
        setTimeout(() => {
            promoBtn.innerHTML = '<i class="fas fa-tag"></i> Применить';
            promoBtn.disabled = false;
            
            if (promoCode.toLowerCase() === 'welcome10') {
                this.showNotification('Промокод применен! Скидка 10%', 'success');
                promoInput.value = '';
            } else {
                this.showNotification('Промокод не найден', 'error');
            }
        }, 1500);
    }

    showLoading(button) {
        const originalText = button.innerHTML;
        button.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Обновление...';
        button.disabled = true;
        
        // Восстанавливаем кнопку через 2 секунды
        setTimeout(() => {
            button.innerHTML = originalText;
            button.disabled = false;
        }, 2000);
    }

    showNotification(message, type = 'info') {
        const notification = document.createElement('div');
        notification.className = `notification notification-${type}`;
        notification.innerHTML = `
            <div class="notification-content">
                <i class="fas fa-${this.getNotificationIcon(type)}"></i>
                <span>${message}</span>
            </div>
        `;
        
        document.body.appendChild(notification);
        
        setTimeout(() => {
            notification.classList.add('show');
        }, 100);
        
        setTimeout(() => {
            notification.classList.remove('show');
            setTimeout(() => {
                if (notification.parentNode) {
                    notification.parentNode.removeChild(notification);
                }
            }, 300);
        }, 3000);
    }

    getNotificationIcon(type) {
        const icons = {
            'success': 'check-circle',
            'error': 'exclamation-circle',
            'warning': 'exclamation-triangle',
            'info': 'info-circle'
        };
        return icons[type] || 'info-circle';
    }
}

// Инициализация при загрузке страницы
document.addEventListener('DOMContentLoaded', () => {
    new CartManager();
});

// Дополнительные стили для модальных окон и уведомлений
const additionalStyles = `
<style>
.cart-modal-overlay {
    position: fixed;
    top: 0;
    left: 0;
    right: 0;
    bottom: 0;
    background: rgba(0, 0, 0, 0.5);
    display: none;
    align-items: center;
    justify-content: center;
    z-index: 10000;
    opacity: 0;
    transition: opacity 0.3s ease;
}

.cart-modal-overlay.show {
    opacity: 1;
}

.cart-modal {
    background: white;
    border-radius: 12px;
    box-shadow: 0 20px 40px rgba(0, 0, 0, 0.2);
    max-width: 400px;
    width: 90%;
    transform: scale(0.8);
    transition: transform 0.3s ease;
}

.cart-modal-overlay.show .cart-modal {
    transform: scale(1);
}

.cart-modal-header {
    padding: 20px 20px 0;
    display: flex;
    justify-content: space-between;
    align-items: center;
}

.cart-modal-header h3 {
    margin: 0;
    color: #333;
}

.cart-modal-close {
    background: none;
    border: none;
    font-size: 24px;
    cursor: pointer;
    color: #666;
    padding: 0;
    width: 30px;
    height: 30px;
    display: flex;
    align-items: center;
    justify-content: center;
}

.cart-modal-body {
    padding: 20px;
}

.cart-modal-footer {
    padding: 0 20px 20px;
    display: flex;
    gap: 10px;
    justify-content: flex-end;
}

.notification-content {
    display: flex;
    align-items: center;
    gap: 10px;
}

.notification-content i {
    font-size: 18px;
}

.animate-in {
    animation: slideInUp 0.6s ease-out forwards;
}

@keyframes slideInUp {
    from {
        opacity: 0;
        transform: translateY(30px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

@keyframes slideInRight {
    from {
        opacity: 0;
        transform: translateX(100%);
    }
    to {
        opacity: 1;
        transform: translateX(0);
    }
}

.quantity-input-group.focused {
    box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.1);
    border-radius: 8px;
}
</style>
`;

// Добавляем стили в head
document.head.insertAdjacentHTML('beforeend', additionalStyles);
