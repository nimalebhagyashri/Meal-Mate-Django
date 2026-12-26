# from django.shortcuts import render, get_object_or_404, redirect
# from django.http import HttpResponse
# from delivery.models import Customer, Restaurant, MenuItem, Cart
# from django.contrib import messages  # To display messages to the user

# import razorpay
# from django.conf import settings

from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from delivery.models import Customer, Restaurant, MenuItem, Cart
from django.contrib import messages

from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required

import razorpay
from django.conf import settings

from rest_framework.views import APIView
from rest_framework.response import Response

from .serializers import RestaurantSerializer
from rest_framework import status

from django.shortcuts import get_object_or_404

from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView

from rest_framework.viewsets import ModelViewSet

from rest_framework.permissions import IsAuthenticated

from .models import Customer, Restaurant, MenuItem, Cart, CartItem
from django.shortcuts import get_object_or_404, redirect
from django.contrib import messages


# Home Page
def index(request):
    return render(request, 'delivery/index.html')

# Sign In Page
def signin(request):
    return render(request, 'delivery/signin.html')

# Sign Up Page
def signup(request):
    return render(request, 'delivery/signup.html')

# Handle Login
# def handle_login(request):
#     if request.method == 'POST':
#         username = request.POST.get('username')
#         password = request.POST.get('password')

#         try:
#             # Check if the customer exists
#             # Customer.objects.get(username=username, password=password)
#             user = authenticate(request, username=username, password=password)
#             if user is not None:
#                 login(request, user)
#             if username == 'admin':
#                 return render(request, 'delivery/admin_home.html')
#             else:
#                 restaurants = Restaurant.objects.all()
#                 return render(request, 'delivery/customer_home.html', {"restaurants": restaurants, "username":username})
            
#         except Customer.DoesNotExist:
#             return render(request, 'delivery/fail.html')
#     return HttpResponse("Invalid request")

#handle login
# Handle Login
def handle_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)

            if user.is_staff:
                return render(request, 'delivery/admin_home.html')

            restaurants = Restaurant.objects.all()

            return render(request, 'delivery/customer_home.html', {
                "restaurants": restaurants,
                "username": username
            })

        else:
            return render(request, 'delivery/fail.html')

    return HttpResponse("Invalid request")

def handle_logout(request):
    logout(request)
    return redirect('index')

# Handle Sign Up
    # def handle_signup(request):
    #     if request.method == 'POST':
    #         username = request.POST.get('username')
    #         password = request.POST.get('password')
    #         email = request.POST.get('email')
    #         mobile = request.POST.get('mobile')
    #         address = request.POST.get('address')

    #         # Check for duplicate username
    #         if not Customer.objects.filter(username=username).exists():
    #             Customer.objects.create(
    #                 username=username,
    #                 password=password,
    #                 email=email,
    #                 mobile=mobile,
    #                 address=address
    #             )
    #             return render(request, 'delivery/signin.html')

    #     return HttpResponse("Invalid request")

#handle sign up
def handle_signup(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        email = request.POST.get('email')
        mobile = request.POST.get('mobile')
        address = request.POST.get('address')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists!")
            return redirect('signup')

        user = User.objects.create_user(
            username=username,
            password=password,
            email=email
        )

        Customer.objects.create(
            user=user,
            mobile=mobile,
            address=address
        )

        messages.success(request, "Signup successful! Please login.")
        return redirect('signin')

    return redirect('signup')

# Add Restaurant Page
def add_restaurant_page(request):
    return render(request, 'delivery/add_restaurant.html')

# Add Restaurant
def add_restaurant(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        picture = request.POST.get('picture')
        cuisine = request.POST.get('cuisine')
        rating = request.POST.get('rating')

        Restaurant.objects.create(name=name, picture=picture, cuisine=cuisine, rating=rating)

        restaurants = Restaurant.objects.all()
        return render(request, 'delivery/show_restaurants.html', {"restaurants": restaurants})

    return HttpResponse("Invalid request")

# Show Restaurants
def show_restaurant_page(request):
    restaurants = Restaurant.objects.all()
    return render(request, 'delivery/show_restaurants.html', {"restaurants": restaurants})

# Restaurant Menu
def restaurant_menu(request, restaurant_id):
    restaurant = get_object_or_404(Restaurant, id=restaurant_id)

    if request.method == 'POST':
        name = request.POST.get('name')
        description = request.POST.get('description')
        price = request.POST.get('price')
        is_veg = request.POST.get('is_veg') == 'on'
        picture = request.POST.get('picture')

        MenuItem.objects.create(
            restaurant=restaurant,
            name=name,
            description=description,
            price=price,
            is_veg=is_veg,
            picture=picture
        )
        return redirect('restaurant_menu', restaurant_id=restaurant.id)

    menu_items = restaurant.menu_items.all()
    return render(request, 'delivery/menu.html', {
        'restaurant': restaurant,
        'menu_items': menu_items,
    })

# Update Restaurant Page
def update_restaurant_page(request, restaurant_id):
    restaurant = get_object_or_404(Restaurant, id=restaurant_id)
    return render(request, 'delivery/update_restaurant_page.html', {"restaurant": restaurant})

# Update Restaurant
def update_restaurant(request, restaurant_id):
    restaurant = get_object_or_404(Restaurant, id=restaurant_id)

    if request.method == 'POST':
        restaurant.name = request.POST.get('name')
        restaurant.picture = request.POST.get('picture')
        restaurant.cuisine = request.POST.get('cuisine')
        restaurant.rating = request.POST.get('rating')
        restaurant.save()

        restaurants = Restaurant.objects.all()
        return render(request, 'delivery/show_restaurants.html', {"restaurants": restaurants})

# Delete Restaurant
def delete_restaurant(request, restaurant_id):
    restaurant = get_object_or_404(Restaurant, id=restaurant_id)
    restaurant.delete()

    restaurants = Restaurant.objects.all()
    return render(request, 'delivery/show_restaurants.html', {"restaurants": restaurants})


# Update Menu item Page
def update_menuItem_page(request, menuItem_id):
    menuItem = get_object_or_404(MenuItem, id=menuItem_id)
    return render(request, 'delivery/update_menuItem_page.html', {"item": menuItem})

# Update MenuItem
def update_menuItem(request, menuItem_id):
    menuItem = get_object_or_404(MenuItem, id=menuItem_id)

    if request.method == 'POST':
        menuItem.name = request.POST.get('name')
        menuItem.description = request.POST.get('description')
        menuItem.price = request.POST.get('price')
        menuItem.is_veg = request.POST.get('is_veg') == 'on'
        menuItem.picture = request.POST.get('picture')

        menuItem.save()

        restaurants = Restaurant.objects.all()
        return render(request, 'delivery/show_restaurants.html', {"restaurants": restaurants})

# Delete menuItem
def delete_menuItem(request, menuItem_id):
    menuItem = get_object_or_404(MenuItem, id=menuItem_id)
    menuItem.delete()

    restaurants = Restaurant.objects.all()
    return render(request, 'delivery/show_restaurants.html', {"restaurants": restaurants})


# Customer Menu
# def customer_menu(request, restaurant_id, username):
@login_required

def customer_menu(request, restaurant_id):
    restaurant = get_object_or_404(Restaurant, id=restaurant_id)
    menu_items = restaurant.menu_items.all()

    customer = get_object_or_404(Customer, user=request.user)

    cart = Cart.objects.filter(customer=customer).first()

    if cart:
        cart_items = {
            ci.item_id: ci.quantity
            for ci in cart.cart_items.all()
        }
    else:
        cart_items = {}

    for item in menu_items:
        item.cart_quantity = cart_items.get(item.id, 0)

    return render(request, 'delivery/customer_menu.html', {
        'restaurant': restaurant,
        'menu_items': menu_items,
        'username': request.user.username
    })

# def customer_menu(request, restaurant_id):
#     restaurant = get_object_or_404(Restaurant, id=restaurant_id)
#     menu_items = restaurant.menu_items.all()
#     return render(request, 'delivery/customer_menu.html', {
#         'restaurant': restaurant,
#         'menu_items': menu_items,
#         'username': request.user.username
#     })

# Add items to cart


@login_required
def add_to_cart(request, item_id):

    customer = get_object_or_404(Customer, user=request.user)
    item = get_object_or_404(MenuItem, id=item_id)

    cart, created = Cart.objects.get_or_create(customer=customer)

    cart_item, created = CartItem.objects.get_or_create(
        cart=cart,
        item=item,
        defaults={'quantity': 1}
    )

    if not created:
        cart_item.quantity += 1
        cart_item.save()

    messages.success(request, f"{item.name} added to your cart!")

    if request.POST.get('next') == 'cart':
        return redirect('show_cart_page')

    return redirect('customer_menu', restaurant_id=item.restaurant.id)
# def add_to_cart(request, item_id):
#     # Check user and item
#     # customer = get_object_or_404(Customer, username=username)
#     customer = get_object_or_404(Customer, user=request.user)
#     item = get_object_or_404(MenuItem, id=item_id)

#     # Get or create a cart for the customer
#     cart, created = Cart.objects.get_or_create(customer=customer)

#     # Add the item to the cart
#     cart.items.add(item)

#     # Add a success message
#     messages.success(request, f"{item.name} added to your cart!")

#     # Stay on the same menu page
#     return redirect('customer_menu', restaurant_id=item.restaurant.id)
    


# Show Cart
@login_required
# def show_cart_page(request):
#     # Fetch the customer's cart
#     # customer = get_object_or_404(Customer, username=username)
#     customer = get_object_or_404(Customer, user=request.user)
#     cart = Cart.objects.filter(customer=customer).first()

#     # Fetch cart items and total price
#     items = cart.items.all() if cart else []
#     total_price = cart.total_price() if cart else 0

#     return render(request, 'delivery/cart.html', {
#         'items': items,
#         'total_price': total_price,
#         'username': request.user.username,
#     })



def show_cart_page(request):

    customer = get_object_or_404(
        Customer,
        user=request.user
    )

    cart = Cart.objects.filter(customer=customer).first()

    if cart:
        items = cart.cart_items.select_related('item')

        total_price = sum(
            cart_item.item.price * cart_item.quantity
            for cart_item in items
        )
    else:
        items = []
        total_price = 0

    return render(request, 'delivery/cart.html', {
        'items': items,
        'total_price': total_price,
        'username': request.user.username,
    })


# Checkout View
@login_required
def checkout(request):
    # Fetch customer and their cart
    # customer = get_object_or_404(Customer, username=username)
    customer = get_object_or_404(Customer, user=request.user)
    cart = Cart.objects.filter(customer=customer).first()
    # cart_items = cart.items.all() if cart else []
    cart_items = cart.cart_items.select_related('item') if cart else []
    total_price = cart.total_price() if cart else 0

    if total_price == 0:
        return render(request, 'delivery/checkout.html', {
            'error': 'Your cart is empty!',
        })

    # Initialize Razorpay client
    client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))

    # Create Razorpay order
    order_data = {
        'amount': int(total_price * 100),  # Amount in paisa
        'currency': 'INR',
        'payment_capture': '1',  # Automatically capture payment
    }
    order = client.order.create(data=order_data)

    # Pass the order details to the frontend
    return render(request, 'delivery/checkout.html', {
        'username':  request.user.username,
        'cart_items': cart_items,
        'total_price': total_price,
        'razorpay_key_id': settings.RAZORPAY_KEY_ID,
        'order_id': order['id'],  # Razorpay order ID
        'amount': total_price,
    })


# Orders Page
@login_required
def orders(request):
    # customer = get_object_or_404(Customer, username=username)
    customer = get_object_or_404(Customer, user=request.user)
    cart = Cart.objects.filter(customer=customer).first()

    # Fetch cart items and total price before clearing the cart
    # cart_items = cart.items.all() if cart else []
    cart_items = list(cart.cart_items.select_related('item')) if cart else []
    total_price = cart.total_price() if cart else 0

    # Clear the cart after fetching its details
    if cart:
        # cart.items.clear()
        cart.cart_items.all().delete()

    return render(request, 'delivery/orders.html', {
        'username': request.user.username,
        'customer': customer,
        'cart_items': cart_items,
        'total_price': total_price,
    })


#DRF api part
# class RestaurantListAPI(APIView):

#     def get(self, request):
#         restaurants = Restaurant.objects.all()

#         data = []

#         for restaurant in restaurants:
#             data.append({
#                 "id": restaurant.id,
#                 "name": restaurant.name,
#                 "cuisine": restaurant.cuisine,
#                 "rating": restaurant.rating,
#                 "picture": restaurant.picture
#             })

#         return Response(data)


#Serializer part
class RestaurantListAPI(APIView):

    def get(self, request):
        restaurants = Restaurant.objects.all()

        serializer = RestaurantSerializer(
            restaurants,
            many=True
        )

        return Response(serializer.data)

    def post(self, request):
        serializer = RestaurantSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

#Day 24- Generic api view & api view 
class RestaurantListCreateAPI(ListCreateAPIView):

    queryset = Restaurant.objects.all()
    serializer_class = RestaurantSerializer
#Day 24- Generic api view & api view 
class RestaurantDetailGenericAPI(RetrieveUpdateDestroyAPIView):

    queryset = Restaurant.objects.all()
    serializer_class = RestaurantSerializer


#Day 23- normal api class
class RestaurantDetailAPI(APIView):
    def get(self, request, pk):
        restaurant = get_object_or_404(Restaurant, pk=pk)
        serializer = RestaurantSerializer(restaurant)
        return Response(serializer.data)

    def put(self, request, pk):
        restaurant = get_object_or_404(Restaurant, pk=pk)

        serializer = RestaurantSerializer(
            restaurant,
            data=request.data
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def patch(self, request, pk):
        restaurant = get_object_or_404(Restaurant, pk=pk)

        serializer = RestaurantSerializer(
            restaurant,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def delete(self, request, pk):
        restaurant = get_object_or_404(Restaurant, pk=pk)
        restaurant.delete()

        return Response(
            {"message": "Restaurant deleted successfully"},
            status=status.HTTP_204_NO_CONTENT
        )

#Day 25- ViewSet म्हणजे काय?
class RestaurantViewSet(ModelViewSet):
    queryset = Restaurant.objects.all()
    serializer_class = RestaurantSerializer
    permission_classes = [IsAuthenticated]


@login_required
def decrease_cart_item(request, item_id):

    customer = get_object_or_404(Customer, user=request.user)

    cart = get_object_or_404(Cart, customer=customer)

    cart_item = get_object_or_404(
        CartItem,
        cart=cart,
        item_id=item_id
    )

    restaurant_id = cart_item.item.restaurant.id

    if cart_item.quantity > 1:
        cart_item.quantity -= 1
        cart_item.save()
    else:
        cart_item.delete()

    if request.POST.get('next') == 'cart':
        return redirect('show_cart_page')

    return redirect('customer_menu', restaurant_id=restaurant_id)


