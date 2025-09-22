
from django.db import models

class MenuItem(models.Model):
    name = models.CharField(max_length=120)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    is_signature = models.BooleanField(default=False)
    image_url = models.URLField(blank=True, help_text='Link to photo (optional)')

    class Meta:
        ordering = ['name']

    def __str__(self):
        return f"{self.name} - {self.price}"
