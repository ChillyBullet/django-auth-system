from django.urls import path
from business.views import ProductListView, ProductDetailView, OrderListView

urlpatterns = [
    path('products/', ProductListView.as_view(), name='products'),
    path('products/<int:product_id>/', ProductDetailView.as_view(), name='product-detail'),
    path('orders/', OrderListView.as_view(), name='orders'),
]
