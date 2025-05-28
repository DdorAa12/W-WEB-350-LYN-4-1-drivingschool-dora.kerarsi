from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    is_secretary = models.BooleanField(default=False)
    
    class Meta:
        verbose_name = "User"
        verbose_name_plural = "Users"
        db_table = 'accounts_user'

class Package(models.Model):
        staff = models.ForeignKey('User', on_delete=models.CASCADE, related_name='staff_packages')
        student = models.ForeignKey('User', on_delete=models.CASCADE, related_name='student_packages')
        price = models.DecimalField(max_digits=10, decimal_places=2)

class Meta:
    verbose_name = "Package"
    verbose_name_plural = "Packages"