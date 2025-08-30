from django.db import models
from decimal import Decimal


class Category(models.Model):
 name = models.CharField(max_length=100, unique=True)


class Meta:
 ordering = ["name"]


def __str__(self):
 return self.name


class Product(models.Model):
 name = models.CharField(max_length=200)
 category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
 price = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal("0.00"))
 image_url = models.URLField(blank=True) # keep it simple (no MEDIA setup needed)
 description = models.TextField(blank=True)


class Meta:
 ordering = ["name"]


def __str__(self):
 return self.name
