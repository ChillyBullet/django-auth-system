from permissions.models import UserRole, AccessRoleRule, BusinessElement
from django.http import JsonResponse

class PermissionChecker:
    @staticmethod
    def check_permission(user, element_code, action):
        """
        Проверяет наличие прав у пользователя
        action: 'read', 'read_all', 'create', 'update', 'update_all', 'delete', 'delete_all'
        """
        # Получаем роли пользователя
        user_roles = UserRole.objects.filter(user=user).select_related('role')
        
        # Получаем бизнес-элемент
        try:
            element = BusinessElement.objects.get(code=element_code)
        except BusinessElement.DoesNotExist:
            return False
        
        # Проверяем права для каждой роли
        for user_role in user_roles:
            try:
                rule = AccessRoleRule.objects.get(
                    role=user_role.role,
                    element=element
                )
                
                # Проверяем конкретное право
                if action == 'read' and rule.read_permission:
                    return True
                elif action == 'read_all' and rule.read_all_permission:
                    return True
                elif action == 'create' and rule.create_permission:
                    return True
                elif action == 'update' and rule.update_permission:
                    return True
                elif action == 'update_all' and rule.update_all_permission:
                    return True
                elif action == 'delete' and rule.delete_permission:
                    return True
                elif action == 'delete_all' and rule.delete_all_permission:
                    return True
                    
            except AccessRoleRule.DoesNotExist:
                continue
        
        return False
    
    @staticmethod
    def check_owner_permission(user, element_code, action, resource_owner_id=None):
        """
        Проверяет права владельца (если действие только на свои ресурсы)
        """
        if '_all' in action:
            # Для действий на все ресурсы проверяем соответствующее право
            base_action = action.replace('_all', '')
            return PermissionChecker.check_permission(user, element_code, action)
        else:
            # Для действий на свои ресурсы
            if resource_owner_id and user.id == resource_owner_id:
                return PermissionChecker.check_permission(user, element_code, action)
            return False
