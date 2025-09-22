from rest_framework import permissions


class IsOwnerOrReadOnly(permissions.BasePermission):
    """
    Разрешение только для владельца объекта или только для чтения.
    """
    
    def has_object_permission(self, request, view, obj):
        # Разрешения на чтение для любого запроса
        if request.method in permissions.SAFE_METHODS:
            return True
        
        # Разрешения на запись только для владельца объекта
        return obj.user == request.user


class IsAdminOrReadOnly(permissions.BasePermission):
    """
    Разрешение только для администраторов или только для чтения.
    """
    
    def has_permission(self, request, view):
        # Разрешения на чтение для любого запроса
        if request.method in permissions.SAFE_METHODS:
            return True
        
        # Разрешения на запись только для администраторов
        return request.user and request.user.is_staff


class IsOwnerOrAdmin(permissions.BasePermission):
    """
    Разрешение для владельца объекта или администратора.
    """
    
    def has_object_permission(self, request, view, obj):
        # Разрешения для администраторов
        if request.user and request.user.is_staff:
            return True
        
        # Разрешения для владельца объекта
        return obj.user == request.user


class IsAuthenticatedOrReadOnly(permissions.BasePermission):
    """
    Разрешение для аутентифицированных пользователей или только для чтения.
    """
    
    def has_permission(self, request, view):
        # Разрешения на чтение для любого запроса
        if request.method in permissions.SAFE_METHODS:
            return True
        
        # Разрешения на запись только для аутентифицированных пользователей
        return request.user and request.user.is_authenticated


class IsAdminOrOwnerOrReadOnly(permissions.BasePermission):
    """
    Разрешение для администраторов, владельцев или только для чтения.
    """
    
    def has_permission(self, request, view):
        # Разрешения на чтение для любого запроса
        if request.method in permissions.SAFE_METHODS:
            return True
        
        # Разрешения на запись для аутентифицированных пользователей
        return request.user and request.user.is_authenticated
    
    def has_object_permission(self, request, view, obj):
        # Разрешения на чтение для любого запроса
        if request.method in permissions.SAFE_METHODS:
            return True
        
        # Разрешения для администраторов
        if request.user and request.user.is_staff:
            return True
        
        # Разрешения для владельца объекта
        return obj.user == request.user
