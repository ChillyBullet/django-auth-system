import jwt
from django.conf import settings
from django.http import JsonResponse
from accounts.models import User
from datetime import datetime

class JWTAuthenticationMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # Пропускаем аутентификацию для публичных эндпоинтов
        public_paths = ['/api/auth/register/', '/api/auth/login/']
        if request.path in public_paths:
            return self.get_response(request)

        # Получаем токен из заголовка Authorization
        auth_header = request.headers.get('Authorization')

        if not auth_header:
            return JsonResponse(
                {'error': 'Требуется аутентификация'}, 
                status=401
            )

        try:
            # Формат: Bearer <token>
            token = auth_header.split(' ')[1]

            # Декодируем JWT токен
            payload = jwt.decode(
                token,
                settings.JWT_SECRET_KEY,
                algorithms=[settings.JWT_ALGORITHM]
            )

            # Проверяем срок действия токена
            if datetime.utcfromtimestamp(payload['exp']) < datetime.utcnow():
                return JsonResponse(
                    {'error': 'Токен истек'},
                    status=401
                )

            # Получаем пользователя
            user_id = payload.get('user_id')
            try:
                user = User.objects.get(id=user_id, is_active=True)
                request.user = user
            except User.DoesNotExist:
                return JsonResponse(
                    {'error': 'Пользователь не найден или не активен'}, 
                    status=401
                )

        except (jwt.InvalidTokenError, IndexError, KeyError):
            return JsonResponse(
                {'error': 'Неверный токен'}, 
                status=401
            )

        response = self.get_response(request)
        return response
