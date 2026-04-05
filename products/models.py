from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=200)
    category = models.CharField(max_length=100)
    price = models.FloatField()
    description = models.TextField(blank=True, null=True)

    image = models.ImageField(upload_to='products/', null=True, blank=True)  # 👈 MUST

    def __str__(self):
        return self.name
    class Meta:
        verbose_name = "Product"          
        verbose_name_plural = "Product"