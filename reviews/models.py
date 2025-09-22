
from django.db import models

RATING_CHOICES = [(i, str(i)) for i in range(1,6)]

class Review(models.Model):
    name = models.CharField(max_length=120)
    rating = models.IntegerField(choices=RATING_CHOICES)
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    approved = models.BooleanField(default=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} ({self.rating})"
