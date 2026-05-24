from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name = 'home'),
    path('product/<int:pk>/', views.product_detail_view, name = 'product_detail'),
    path('signup/', views.signup_view, name = 'signup'),
    path('login/', views.login_view, name = 'login'),
    path('logout/', views.logout_view, name = 'logout'),
    path('product/new/', views.product_create_view, name='product_create'),
    path('product/<int:pk>/edit/', views.product_update_view, name='product_update'),
    path('product/<int:pk>/delete/', views.product_delete_view, name='product_delete'),
    path('product/<int:pk>/buy/', views.buy_now_view, name='buy_now'),
]