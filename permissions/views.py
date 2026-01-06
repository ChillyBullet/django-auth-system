from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.exceptions import PermissionDenied
from django.http import JsonResponse
from permissions.models import Role, UserRole, BusinessElement, AccessRoleRule
from permissions.utils import PermissionChecker
from accounts.models import User
from django.shortcuts import get_object_or_404

class RoleListView(APIView):
    def get(self, request):
        # Проверяем права на чтение правил доступа
        if not PermissionChecker.check_permission(request.user, 'access_rules', 'read_all'):
            raise PermissionDenied("Нет прав для просмотра ролей")
        
        roles = Role.objects.all()
        data = [{'id': role.id, 'name': role.name, 'description': role.description} for role in roles]
        return Response(data)


class AssignRoleView(APIView):
    def post(self, request):
        # Только администраторы могут назначать роли
        if not PermissionChecker.check_permission(request.user, 'access_rules', 'update_all'):
            raise PermissionDenied("Нет прав для назначения ролей")
        
        user_id = request.data.get('user_id')
        role_id = request.data.get('role_id')
        
        if not user_id or not role_id:
            return Response(
                {'error': 'Требуются user_id и role_id'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            user = User.objects.get(id=user_id, is_active=True)
            role = Role.objects.get(id=role_id)
            
            # Проверяем, не назначена ли уже роль
            if UserRole.objects.filter(user=user, role=role).exists():
                return Response(
                    {'error': 'Роль уже назначена пользователю'}, 
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            UserRole.objects.create(user=user, role=role)
            return Response({'message': f'Роль {role.name} назначена пользователю {user.email}'})
            
        except User.DoesNotExist:
            return Response({'error': 'Пользователь не найден'}, status=status.HTTP_404_NOT_FOUND)
        except Role.DoesNotExist:
            return Response({'error': 'Роль не найдена'}, status=status.HTTP_404_NOT_FOUND)


class AccessRuleListView(APIView):
    def get(self, request):
        # Проверяем права на чтение правил доступа
        if not PermissionChecker.check_permission(request.user, 'access_rules', 'read_all'):
            raise PermissionDenied("Нет прав для просмотра правил доступа")
        
        rules = AccessRoleRule.objects.select_related('role', 'element').all()
        data = []
        for rule in rules:
            data.append({
                'id': rule.id,
                'role': rule.role.name,
                'element': rule.element.name,
                'permissions': {
                    'read': rule.read_permission,
                    'read_all': rule.read_all_permission,
                    'create': rule.create_permission,
                    'update': rule.update_permission,
                    'update_all': rule.update_all_permission,
                    'delete': rule.delete_permission,
                    'delete_all': rule.delete_all_permission,
                }
            })
        return Response(data)


class UpdateAccessRuleView(APIView):
    def put(self, request, rule_id):
        # Только администраторы могут изменять правила
        if not PermissionChecker.check_permission(request.user, 'access_rules', 'update_all'):
            raise PermissionDenied("Нет прав для изменения правил доступа")
        
        rule = get_object_or_404(AccessRoleRule, id=rule_id)
        
        permissions = request.data.get('permissions', {})
        
        # Обновляем права
        rule.read_permission = permissions.get('read', rule.read_permission)
        rule.read_all_permission = permissions.get('read_all', rule.read_all_permission)
        rule.create_permission = permissions.get('create', rule.create_permission)
        rule.update_permission = permissions.get('update', rule.update_permission)
        rule.update_all_permission = permissions.get('update_all', rule.update_all_permission)
        rule.delete_permission = permissions.get('delete', rule.delete_permission)
        rule.delete_all_permission = permissions.get('delete_all', rule.delete_all_permission)
        
        rule.save()
        
        return Response({
            'message': 'Правило успешно обновлено',
            'rule': {
                'id': rule.id,
                'role': rule.role.name,
                'element': rule.element.name,
                'permissions': {
                    'read': rule.read_permission,
                    'read_all': rule.read_all_permission,
                    'create': rule.create_permission,
                    'update': rule.update_permission,
                    'update_all': rule.update_all_permission,
                    'delete': rule.delete_permission,
                    'delete_all': rule.delete_all_permission,
                }
            }
        })


class CheckPermissionView(APIView):
    def post(self, request):
        # Этот эндпоинт доступен всем аутентифицированным пользователям
        element_code = request.data.get('element_code')
        action = request.data.get('action')
        
        if not element_code or not action:
            return Response(
                {'error': 'Требуются element_code и action'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        has_permission = PermissionChecker.check_permission(request.user, element_code, action)
        
        return Response({
            'has_permission': has_permission,
            'user_id': request.user.id,
            'element_code': element_code,
            'action': action
        })
