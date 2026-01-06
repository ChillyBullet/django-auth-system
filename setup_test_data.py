import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'auth_system.settings')
django.setup()

from accounts.models import User
from permissions.models import Role, UserRole, BusinessElement, AccessRoleRule

def setup_test_data():
    print("Создание тестовых данных...")
    
    # Создаем тестовых пользователей
    users_data = [
        {'email': 'admin@example.com', 'first_name': 'Администратор', 'last_name': 'Системы', 'password': 'Admin123!'},
        {'email': 'manager@example.com', 'first_name': 'Менеджер', 'last_name': 'Отдела', 'password': 'Manager123!'},
        {'email': 'user1@example.com', 'first_name': 'Иван', 'last_name': 'Иванов', 'password': 'User123!'},
        {'email': 'user2@example.com', 'first_name': 'Мария', 'last_name': 'Петрова', 'password': 'User123!'},
    ]
    
    for user_data in users_data:
        if not User.objects.filter(email=user_data['email']).exists():
            user = User.objects.create(
                first_name=user_data['first_name'],
                last_name=user_data['last_name'],
                email=user_data['email']
            )
            user.set_password(user_data['password'])
            user.save()
            print(f"Создан пользователь: {user.email}")
    
    # Создаем роли
    roles_data = [
        {'name': 'admin', 'description': 'Администратор системы'},
        {'name': 'manager', 'description': 'Менеджер'},
        {'name': 'user', 'description': 'Обычный пользователь'},
    ]
    
    for role_data in roles_data:
        role, created = Role.objects.get_or_create(
            name=role_data['name'],
            defaults={'description': role_data['description']}
        )
        if created:
            print(f"Создана роль: {role.name}")
    
    # Назначаем роли пользователям
    admin_user = User.objects.get(email='admin@example.com')
    manager_user = User.objects.get(email='manager@example.com')
    user1 = User.objects.get(email='user1@example.com')
    user2 = User.objects.get(email='user2@example.com')
    
    admin_role = Role.objects.get(name='admin')
    manager_role = Role.objects.get(name='manager')
    user_role = Role.objects.get(name='user')
    
    # Назначение ролей
    UserRole.objects.get_or_create(user=admin_user, role=admin_role)
    UserRole.objects.get_or_create(user=admin_user, role=manager_role)
    UserRole.objects.get_or_create(user=admin_user, role=user_role)
    UserRole.objects.get_or_create(user=manager_user, role=manager_role)
    UserRole.objects.get_or_create(user=manager_user, role=user_role)
    UserRole.objects.get_or_create(user=user1, role=user_role)
    UserRole.objects.get_or_create(user=user2, role=user_role)
    
    print("Роли назначены пользователям")
    
    # Создаем бизнес-элементы
    elements_data = [
        {'name': 'Товары', 'code': 'products'},
        {'name': 'Заказы', 'code': 'orders'},
        {'name': 'Пользователи', 'code': 'users'},
        {'name': 'Правила доступа', 'code': 'access_rules'},
    ]
    
    for element_data in elements_data:
        element, created = BusinessElement.objects.get_or_create(
            code=element_data['code'],
            defaults={'name': element_data['name']}
        )
        if created:
            print(f"Создан бизнес-элемент: {element.name}")
    
    # Создаем правила доступа для роли администратора
    # Обратите внимание: используем правильные имена полей с суффиксом _permission
    admin_access_rules = [
        ('products', {
            'read_permission': True, 
            'read_all_permission': True, 
            'create_permission': True, 
            'update_permission': True, 
            'update_all_permission': True, 
            'delete_permission': True, 
            'delete_all_permission': True
        }),
        ('orders', {
            'read_permission': True, 
            'read_all_permission': True, 
            'create_permission': True, 
            'update_permission': True, 
            'update_all_permission': True, 
            'delete_permission': True, 
            'delete_all_permission': True
        }),
        ('users', {
            'read_permission': True, 
            'read_all_permission': True, 
            'create_permission': True, 
            'update_permission': True, 
            'update_all_permission': True, 
            'delete_permission': True, 
            'delete_all_permission': True
        }),
        ('access_rules', {
            'read_permission': True, 
            'read_all_permission': True, 
            'create_permission': True, 
            'update_permission': True, 
            'update_all_permission': True, 
            'delete_permission': True, 
            'delete_all_permission': True
        }),
    ]
    
    for element_code, permissions in admin_access_rules:
        element = BusinessElement.objects.get(code=element_code)
        rule, created = AccessRoleRule.objects.get_or_create(
            role=admin_role,
            element=element,
            defaults=permissions
        )
        if created:
            print(f"Создано правило доступа для администратора: {element.name}")
    
    # Создаем правила доступа для роли менеджера
    manager_access_rules = [
        ('products', {
            'read_permission': True, 
            'read_all_permission': True, 
            'create_permission': True, 
            'update_permission': True, 
            'update_all_permission': True, 
            'delete_permission': False, 
            'delete_all_permission': False
        }),
        ('orders', {
            'read_permission': True, 
            'read_all_permission': True, 
            'create_permission': True, 
            'update_permission': True, 
            'update_all_permission': True, 
            'delete_permission': False, 
            'delete_all_permission': False
        }),
        ('users', {
            'read_permission': True, 
            'read_all_permission': False, 
            'create_permission': False, 
            'update_permission': False, 
            'update_all_permission': False, 
            'delete_permission': False, 
            'delete_all_permission': False
        }),
        ('access_rules', {
            'read_permission': False, 
            'read_all_permission': False, 
            'create_permission': False, 
            'update_permission': False, 
            'update_all_permission': False, 
            'delete_permission': False, 
            'delete_all_permission': False
        }),
    ]
    
    for element_code, permissions in manager_access_rules:
        element = BusinessElement.objects.get(code=element_code)
        rule, created = AccessRoleRule.objects.get_or_create(
            role=manager_role,
            element=element,
            defaults=permissions
        )
        if created:
            print(f"Создано правило доступа для менеджера: {element.name}")
    
    # Создаем правила доступа для роли пользователя
    user_access_rules = [
        ('products', {
            'read_permission': True, 
            'read_all_permission': False, 
            'create_permission': True, 
            'update_permission': True, 
            'update_all_permission': False, 
            'delete_permission': True, 
            'delete_all_permission': False
        }),
        ('orders', {
            'read_permission': True, 
            'read_all_permission': False, 
            'create_permission': True, 
            'update_permission': True, 
            'update_all_permission': False, 
            'delete_permission': True, 
            'delete_all_permission': False
        }),
        ('users', {
            'read_permission': True, 
            'read_all_permission': False, 
            'create_permission': False, 
            'update_permission': False, 
            'update_all_permission': False, 
            'delete_permission': False, 
            'delete_all_permission': False
        }),
        ('access_rules', {
            'read_permission': False, 
            'read_all_permission': False, 
            'create_permission': False, 
            'update_permission': False, 
            'update_all_permission': False, 
            'delete_permission': False, 
            'delete_all_permission': False
        }),
    ]
    
    for element_code, permissions in user_access_rules:
        element = BusinessElement.objects.get(code=element_code)
        rule, created = AccessRoleRule.objects.get_or_create(
            role=user_role,
            element=element,
            defaults=permissions
        )
        if created:
            print(f"Создано правило доступа для пользователя: {element.name}")
    
    print("\n✅ Тестовые данные успешно созданы!")
    print("\nТестовые пользователи:")
    print("1. admin@example.com / Admin123! - Администратор")
    print("2. manager@example.com / Manager123! - Менеджер")
    print("3. user1@example.com / User123! - Обычный пользователь")
    print("4. user2@example.com / User123! - Обычный пользователь")

if __name__ == '__main__':
    setup_test_data()
