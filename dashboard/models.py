from django.db import models
from django.contrib.auth.models import User
import uuid
from django.db import models
from django.utils import timezone
from datetime import timedelta

from django.db import models
from django.contrib.auth.models import User

class Client(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="client_profile")
    company_name = models.CharField(max_length=255, blank=True, null=True)
    phone = models.CharField(max_length=20, blank=True, null=True)

    # 🔥 tracking fields
    last_ip = models.GenericIPAddressField(null=True, blank=True)
    last_login_at = models.DateTimeField(null=True, blank=True)

    license_key = models.CharField(max_length=100, unique=True)
    license_created = models.DateTimeField(auto_now_add=True)
    license_expires = models.DateTimeField()
    license_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.user.username} - {self.company_name}"


def gen_license_key():
    return uuid.uuid4().hex.upper()

class Client(models.Model):
    """Bu model — sizning 'mijoz' yoki litsenziya egasi."""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="client_profile")
    company_name = models.CharField(max_length=200, blank=True)
    phone = models.CharField(max_length=30, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    # License-related fields
    license_key = models.CharField(max_length=64, unique=True, default=gen_license_key)
    license_active = models.BooleanField(default=True)
    license_created = models.DateTimeField(auto_now_add=True)
    license_expires = models.DateTimeField(null=True, blank=True)  # agar amal qilish muddatini belgilash kerak bo'lsa

    # tracking
    last_ip = models.GenericIPAddressField(null=True, blank=True)
    last_login_at = models.DateTimeField(null=True, blank=True)

    notes = models.TextField(blank=True)

    def __str__(self):
        return f"{self.user.username} ({self.license_key[:8]})"

    def set_expiry_days(self, days:int):
        self.license_expires = timezone.now() + timedelta(days=days)
        self.save()

    @property
    def is_license_valid(self):
        if not self.license_active:
            return False
        if self.license_expires:
            return timezone.now() <= self.license_expires
        return True



class Transaction(models.Model):
    TYPE_CHOICES = (
        ("income", "Income"),   # Kirim
        ("expense", "Expense"), # Chiqim
    )

    title = models.CharField(max_length=200)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    type = models.CharField(max_length=10, choices=TYPE_CHOICES)
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} - {self.type} - {self.amount}"


class Report(models.Model):
    month = models.CharField(max_length=20)  # Masalan: "January"
    year = models.IntegerField()
    total_income = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    total_expense = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    def __str__(self):
        return f"{self.month} {self.year}"

class Customer(models.Model):
    name = models.CharField(max_length=150)
    email = models.EmailField(unique=True)
    joined_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Product(models.Model):
    name = models.CharField(max_length=150)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Order(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    total = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
