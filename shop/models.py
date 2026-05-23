# shop/models.py
from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=255)
    price = models.FloatField()

    def product_info(self):
        # Returns: "Laptop costs 30000"
        return f"{self.name} costs {int(self.price) if self.price.is_integer() else self.price}"

    def __str__(self):
        return self.name