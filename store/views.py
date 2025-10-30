from rest_framework import generics, status
from .models import product, Cart,  Order
from django.contrib.auth.models import User
from rest_framework.response import Response
from rest_framework.views import APIView
from django.db import transaction
from rest_framework.permissions import IsAuthenticated
from .serializer import ProductSerializer, RegisterSerializer, CartSerializer, OrderSerializer

# Create your views here.

class product_list(generics.ListCreateAPIView):
    queryset = product.objects.all()
    serializer_class = ProductSerializer


class ProductDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = product.objects.all()
    serializer_class = ProductSerializer
    lookup_field= 'pk' 
    

class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer




class CartListCreateView(generics.ListCreateAPIView):
    serializer_class = CartSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Cart.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class CartDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Cart.objects.all()
    serializer_class = CartSerializer
    permission_classes = [IsAuthenticated]


class OrderListCreateView(generics.ListCreateAPIView):
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Order.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)



class CheckoutView(APIView):
    permission_classes = [IsAuthenticated]

    @transaction.atomic  # ensures all actions succeed or all rollback
    def post(self, request):
        user = request.user
        cart_items = Cart.objects.filter(user=user)

        if not cart_items.exists():
            return Response({"detail": "Your cart is empty."}, status=status.HTTP_400_BAD_REQUEST)

        # calculate total
        total_amount = sum([item.total_price for item in cart_items])

        # create order
        order = Order.objects.create(
            user=user,
            total_amount=total_amount
        )

        # clear the cart after order placed
        cart_items.delete()

        serializer = OrderSerializer(order)
        return Response(
            {
                "message": "Order placed successfully!",
                "order": serializer.data
            },
            status=status.HTTP_201_CREATED
        )
    
from .models import Cart, Order, OrderItem
from django.db import transaction

class CheckoutView(APIView):
    permission_classes = [IsAuthenticated]

    @transaction.atomic
    def post(self, request):
        user = request.user
        cart_items = Cart.objects.filter(user=user)

        if not cart_items.exists():
            return Response({"detail": "Your cart is empty."}, status=status.HTTP_400_BAD_REQUEST)

        # Step 1: Calculate total
        total_amount = sum([item.total_price for item in cart_items])

        # Step 2: Create order
        order = Order.objects.create(user=user, total_amount=total_amount)

        # Step 3: Create OrderItems from cart
        for item in cart_items:
            OrderItem.objects.create(
                order=order,
                product=item.product,
                quantity=item.quantity,
                price=item.product.price
            )

        # Step 4: Clear cart
        cart_items.delete()

        # Step 5: Response
        serializer = OrderSerializer(order)
        return Response({
            "message": "Order placed successfully!",
            "order": serializer.data
        }, status=status.HTTP_201_CREATED)
