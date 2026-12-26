from django.db import models
from django.contrib.auth.models import User

# Create your models here.
# class Customer(models.Model):
#     username = models.CharField(max_length = 20)
#     password = models.CharField(max_length = 20)
#     email = models.CharField(max_length = 20)
#     mobile = models.CharField(max_length = 10)
#     address = models.CharField(max_length = 50)

#     def __str__(self):
#         return f"{self.username} {self.password} {self.email} {self.mobile} {self.address}"

# class Customer(models.Model):
#     user = models.OneToOneField(User, on_delete=models.CASCADE)
#     mobile = models.CharField(max_length=10)
#     address = models.CharField(max_length=50)

#     def __str__(self):
#         return self.user.username

class Customer(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )
    mobile = models.CharField(max_length=10)
    address = models.CharField(max_length=50)

    def __str__(self):
        return self.user.username if self.user else "Unlinked Customer"

class Restaurant(models.Model):
    name = models.CharField(max_length = 20)
    picture = models.URLField(max_length = 200, default="https://cwdaust.com.au/wpress/wp-content/uploads/2015/04/placeholder-restaurant.png")
    cuisine = models.CharField(max_length = 200)
    rating = models.FloatField()

    def __str__(self):
        return f"{self.name} {self.cuisine} {self.rating}/5"
    
class MenuItem(models.Model):
    restaurant = models.ForeignKey(Restaurant, on_delete = models.CASCADE, related_name = "menu_items")
    name = models.CharField(max_length = 20)
    picture = models.URLField(max_length = 200, default="https://cdn-icons-png.flaticon.com/512/1147/1147856.png")
    description = models.CharField(max_length = 200)
    price = models.FloatField()
    is_veg = models.BooleanField(default = True)

    def __str__(self):
        return f"{self.name} {self.description} {self.price}"
    
class Cart(models.Model):
    customer = models.ForeignKey(Customer, on_delete = models.CASCADE, related_name = "cart")
    items = models.ManyToManyField("MenuItem",related_name="carts")

    # def total_price(self):
    #     return sum(item.price for item in self.items.all())

    def total_price(self):
        return sum(
        cart_item.subtotal()
        for cart_item in self.cart_items.all()
    )

    def __str__(self):
        return f"{self.customer.user.username} {self.total_price()}"


class CartItem(models.Model):
    cart = models.ForeignKey(
        Cart,
        on_delete=models.CASCADE,
        related_name="cart_items"
    )

    item = models.ForeignKey(
        MenuItem,
        on_delete=models.CASCADE
    )

    quantity = models.PositiveIntegerField(default=1)

    def subtotal(self):
        return self.item.price * self.quantity

    def __str__(self):
        return f"{self.item.name} - {self.quantity}"