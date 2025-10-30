from django.urls import path
from .views import product_list, ProductDetailView, RegisterView, CartListCreateView,CartDetailView,OrderListCreateView,CheckoutView
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView


urlpatterns = [

    path('signup/', RegisterView.as_view(), name='signup'),
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),


    path('cart/', CartListCreateView.as_view(), name='cart-list'),
    path('cart/<int:pk>/', CartDetailView.as_view(), name='cart-detail'),
    path('orders/', OrderListCreateView.as_view(), name='order-list'),
    path('checkout/', CheckoutView.as_view(), name='checkout'),








    path('products/', product_list.as_view()),
    path('products/<int:pk>', ProductDetailView.as_view())

] 