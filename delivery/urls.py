from django.urls import path
from . import views
from django.contrib.auth.views import LogoutView
from rest_framework.routers import DefaultRouter

from rest_framework.authtoken.views import obtain_auth_token
 
urlpatterns = [
    # Home and authentication paths
    path('', views.index, name='index'),
    path('signin/', views.signin, name='signin'),
    path('signup/', views.signup, name='signup'),
    path('login/', views.handle_login, name='handle_login'),
    path('signup/submit/', views.handle_signup, name='handle_signup'),
    path('logout/', LogoutView.as_view(next_page='index'), name='logout'),

    # Restaurant-related paths
    path('restaurants/add', views.add_restaurant_page, name='add_restaurant_page'),
    path('restaurants/', views.show_restaurant_page, name='show_restaurant_page'),
    path('restaurants/add/', views.add_restaurant, name='add_restaurant'),
    path('restaurants/<int:restaurant_id>/menu/', views.restaurant_menu, name='restaurant_menu'),
    path('restaurants/<int:restaurant_id>/update/', views.update_restaurant, name='update_restaurant'),
    path('restaurants/<int:restaurant_id>/update/page/', views.update_restaurant_page, name='update_restaurant_page'),
    path('restaurants/<int:restaurant_id>/delete/', views.delete_restaurant, name='delete_restaurant'),

    path('menu/<int:menuItem_id>/update/', views.update_menuItem, name='update_menuItem'),
    path('menu/<int:menuItem_id>/update/page/', views.update_menuItem_page, name='update_menuItem_page'),
    path('menu/<int:menuItem_id>/delete/', views.delete_menuItem, name='delete_menuItem'),

    # path('restaurants/<int:restaurant_id>/menu/customer/<str:username>/', views.customer_menu, name='customer_menu'),
    path('restaurants/<int:restaurant_id>/menu/customer/', views.customer_menu, name='customer_menu'),
    # path('cart/<str:username>/', views.show_cart_page, name='show_cart_page'),
    path('cart/', views.show_cart_page, name='show_cart_page'),
    # path('cart/<int:item_id>/add/<str:username>/', views.add_to_cart, name='add_to_cart'),
    path('cart/<int:item_id>/add/', views.add_to_cart, name='add_to_cart'),

    path('decrease_cart_item/<int:item_id>/', views.decrease_cart_item,name='decrease_cart_item'),

    # path('checkout/<str:username>/', views.checkout, name='checkout'),
    path('checkout/', views.checkout, name='checkout'),

    # path('orders/<str:username>/', views.orders, name='orders'),
    path('orders/', views.orders, name='orders'),

    #DRF api
    # path('api/restaurants/', views.RestaurantListAPI.as_view(), name='restaurant_api'),

    # path('api/restaurants/<int:pk>/',views.RestaurantDetailAPI.as_view(),name='restaurant_detail_api'),

    #generic api
    path('api/restaurants/',views.RestaurantListCreateAPI.as_view(),name='restaurant_api'  ),

    path('api/restaurants/<int:pk>/',views.RestaurantDetailGenericAPI.as_view(),name='restaurant_detail_api'),

   path('api/token/', obtain_auth_token),

]
router = DefaultRouter()

router.register('restaurants', views.RestaurantViewSet)

urlpatterns += router.urls
