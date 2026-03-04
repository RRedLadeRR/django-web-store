from django.db import models
from django.conf import settings

# Create your models here.

class Profile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, verbose_name="User")
    birthdate = models.DateField(blank=True, null=True, verbose_name="Date of birth")
    photo = models.ImageField(upload_to="users/%Y/%m/%d", blank=True, verbose_name="User photo")

    class Meta:
        verbose_name = "Profile"
        verbose_name_plural = "Profiles"

    def __str__(self):
        return f"{self.user.username}'s profile"