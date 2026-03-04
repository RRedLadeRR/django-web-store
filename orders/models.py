from decimal import Decimal
from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models
from django.utils.translation import gettext_lazy as _

from coupons.models import Coupon
from shop.models import Product

# Create your models here.

class Order(models.Model):
    first_name = models.CharField(max_length=50, verbose_name=_("Name"))
    last_name = models.CharField(max_length=50, verbose_name=_("Surname"))
    email = models.EmailField(verbose_name=_("Email"))
    city = models.CharField(max_length=50, verbose_name=_("City"))
    address = models.CharField(max_length=250, verbose_name=_("Address"))
    postal_code = models.CharField(max_length=7, verbose_name=_("Postal code"))
    created = models.DateTimeField(auto_now_add=True, verbose_name=_("Created"))
    updated = models.DateTimeField(auto_now_add=True, verbose_name=_("Updated"))
    paid = models.BooleanField(default=False, verbose_name=_("Paid"))
    coupon = models.ForeignKey(Coupon, related_name="orders", null=True, blank=True, on_delete=models.SET_NULL, verbose_name=_("Coupon"))
    discount = models.IntegerField(default=0, validators=[MinValueValidator(0), MaxValueValidator(100)], verbose_name=_("Discount"))

    class Meta:
        ordering = ["-created"]
        indexes = [
            models.Index(fields=["-created"])
        ]
        verbose_name = "Order"
        verbose_name_plural = "Orders"

    def __str__(self):
        return f"Order №{self.id}"
    
    def get_total_cost(self):
        total_cost = self.get_total_cost_before_discount()
        return total_cost - self.get_discount
    
    def get_total_cost_before_discount(self):
        return sum(item.get_cost() for item in self.items.all())
    
    def get_discount(self):
        total_cost = self.get_total_cost_before_discount()
        if self.discount:
            return total_cost * (self.discount / Decimal(100))
        return Decimal(0)
    
class OrderItem(models.Model):
    order = models.ForeignKey(Order, related_name="items", verbose_name="Order", on_delete=models.CASCADE)
    product = models.ForeignKey(Product, related_name="order_items", verbose_name="Product", on_delete=models.CASCADE)
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Price")
    quantity = models.PositiveIntegerField(default=1, verbose_name="Quantity")
    
    def __str__(self):
        return str(self.id)
    
    def get_cost(self):
        return self.price * self.quantity