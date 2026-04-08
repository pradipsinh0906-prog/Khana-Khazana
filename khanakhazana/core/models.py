from django.db import models

class MenuItem(models.Model):
    CATEGORY_CHOICES = [
        ('sabji', 'Sabji (Vegetables)'),
        ('roti', 'Roti (Bread)'),
        ('dal', 'Dal (Lentils)'),
        ('rice', 'Rice'),
    ]
    
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=6, decimal_places=2)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    image = models.ImageField(upload_to='core/images/')
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.name
    
    class Meta:
        ordering = ['category', 'name']
