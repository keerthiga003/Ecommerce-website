from django.urls import path
from myapp import views

urlpatterns = [
    path('products/', views.products_list, name='products_list'),
    path('products/<int:product_id>/', views.product_detail, name='product_detail'),
    path('auth/register/', views.register_user, name='register_user'),
    path('auth/login/', views.login_user, name='login_user'),
    path('auth/profile/', views.user_profile, name='user_profile'),
    path('orders/', views.orders_list, name='orders_list'),
    path('orders/place/', views.place_order, name='place_order'),
]