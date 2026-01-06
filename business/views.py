from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.exceptions import PermissionDenied
from permissions.utils import PermissionChecker

class ProductListView(APIView):
    """Mock представление для списка товаров"""
    
    MOCK_PRODUCTS = [
        {'id': 1, 'name': 'Ноутбук', 'price': 50000, 'owner_id': 1},
        {'id': 2, 'name': 'Смартфон', 'price': 30000, 'owner_id': 2},
        {'id': 3, 'name': 'Планшет', 'price': 25000, 'owner_id': 1},
        {'id': 4, 'name': 'Наушники', 'price': 5000, 'owner_id': 3},
    ]
    
    def get(self, request):
        # Проверяем право на чтение товаров
        if not PermissionChecker.check_permission(request.user, 'products', 'read'):
            raise PermissionDenied("Нет прав для просмотра товаров")
        
        # Если есть право на чтение всех, показываем все товары
        if PermissionChecker.check_permission(request.user, 'products', 'read_all'):
            return Response({'products': self.MOCK_PRODUCTS})
        else:
            # Иначе показываем только свои товары
            user_products = [p for p in self.MOCK_PRODUCTS if p['owner_id'] == request.user.id]
            return Response({'products': user_products})
    
    def post(self, request):
        # Проверяем право на создание товаров
        if not PermissionChecker.check_permission(request.user, 'products', 'create'):
            raise PermissionDenied("Нет прав для создания товаров")
        
        # Создаем mock товар
        new_product = {
            'id': len(self.MOCK_PRODUCTS) + 1,
            'name': request.data.get('name', 'Новый товар'),
            'price': request.data.get('price', 0),
            'owner_id': request.user.id
        }
        
        # В реальном приложении здесь была бы запись в БД
        self.MOCK_PRODUCTS.append(new_product)
        
        return Response({
            'message': 'Товар успешно создан',
            'product': new_product
        }, status=status.HTTP_201_CREATED)


class ProductDetailView(APIView):
    """Mock представление для конкретного товара"""
    
    def get(self, request, product_id):
        # Получаем mock товар
        product = self._get_product_by_id(product_id)
        if not product:
            return Response({'error': 'Товар не найден'}, status=status.HTTP_404_NOT_FOUND)
        
        # Проверяем права
        if product['owner_id'] == request.user.id:
            # Проверяем право на чтение своих товаров
            if not PermissionChecker.check_permission(request.user, 'products', 'read'):
                raise PermissionDenied("Нет прав для просмотра товара")
        else:
            # Проверяем право на чтение всех товаров
            if not PermissionChecker.check_permission(request.user, 'products', 'read_all'):
                raise PermissionDenied("Нет прав для просмотра этого товара")
        
        return Response({'product': product})
    
    def put(self, request, product_id):
        product = self._get_product_by_id(product_id)
        if not product:
            return Response({'error': 'Товар не найден'}, status=status.HTTP_404_NOT_FOUND)
        
        # Проверяем права на обновление
        if product['owner_id'] == request.user.id:
            if not PermissionChecker.check_permission(request.user, 'products', 'update'):
                raise PermissionDenied("Нет прав для обновления товара")
        else:
            if not PermissionChecker.check_permission(request.user, 'products', 'update_all'):
                raise PermissionDenied("Нет прав для обновления этого товара")
        
        # Обновляем mock товар
        product['name'] = request.data.get('name', product['name'])
        product['price'] = request.data.get('price', product['price'])
        
        return Response({
            'message': 'Товар успешно обновлен',
            'product': product
        })
    
    def delete(self, request, product_id):
        product = self._get_product_by_id(product_id)
        if not product:
            return Response({'error': 'Товар не найден'}, status=status.HTTP_404_NOT_FOUND)
        
        # Проверяем права на удаление
        if product['owner_id'] == request.user.id:
            if not PermissionChecker.check_permission(request.user, 'products', 'delete'):
                raise PermissionDenied("Нет прав для удаления товара")
        else:
            if not PermissionChecker.check_permission(request.user, 'products', 'delete_all'):
                raise PermissionDenied("Нет прав для удаления этого товара")
        
        # Удаляем mock товар
        from business.views import ProductListView
        ProductListView.MOCK_PRODUCTS = [p for p in ProductListView.MOCK_PRODUCTS if p['id'] != product_id]
        
        return Response({'message': 'Товар успешно удален'})
    
    def _get_product_by_id(self, product_id):
        from business.views import ProductListView
        for product in ProductListView.MOCK_PRODUCTS:
            if product['id'] == product_id:
                return product
        return None


class OrderListView(APIView):
    """Mock представление для списка заказов"""
    
    MOCK_ORDERS = [
        {'id': 1, 'product': 'Ноутбук', 'status': 'доставлен', 'owner_id': 1},
        {'id': 2, 'product': 'Смартфон', 'status': 'в обработке', 'owner_id': 2},
        {'id': 3, 'product': 'Планшет', 'status': 'отменен', 'owner_id': 1},
    ]
    
    def get(self, request):
        # Проверяем право на чтение заказов
        if not PermissionChecker.check_permission(request.user, 'orders', 'read'):
            raise PermissionDenied("Нет прав для просмотра заказов")
        
        if PermissionChecker.check_permission(request.user, 'orders', 'read_all'):
            return Response({'orders': self.MOCK_ORDERS})
        else:
            user_orders = [o for o in self.MOCK_ORDERS if o['owner_id'] == request.user.id]
            return Response({'orders': user_orders})
