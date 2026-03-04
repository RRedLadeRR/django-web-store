from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models

# Create your models here.
class Coupon(models.Model):
    code = models.CharField(max_length=50, unique=True, verbose_name="Code")
    valid_from = models.DateTimeField(verbose_name="Valid from")
    valid_to = models.DateTimeField(verbose_name="Valid to")
    discount = models.IntegerField(
        validators=[MinValueValidator(0), MaxValueValidator(100)],
        help_text="Percentage (from 0 to 100)",
        verbose_name="Discount",
    )
    active = models.BooleanField(verbose_name="Active")

    class Meta:
        verbose_name = "Coupon"
        verbose_name_plural = "Coupons"

    def __str__(self):
        return self.code