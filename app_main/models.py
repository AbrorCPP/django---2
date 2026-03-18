from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=12, decimal_places=2)

"""
CREATE TABLE Products(
    id int primary key autoincrement,
    name varchat(50),
    price decimal(12,2)
)
"""
