from django.db import models


class Dish(models.Model):
    CATEGORY_CHOICES = [
        ('rice', 'Rice'),
        ('soup', 'Soup & Stew'),
        ('bbq', 'BBQ & Grill'),
        ('noodles', 'Noodles'),
        ('street_food', 'Street Food'),
        ('side', 'Side Dish'),
        ('dessert', 'Dessert'),
    ]

    SPICE_CHOICES = [
        ('mild', 'Mild'),
        ('medium', 'Medium'),
        ('spicy', 'Spicy'),
        ('very_spicy', 'Very Spicy'),
    ]

    name = models.CharField(max_length=200)
    description = models.TextField()
    ingredients = models.TextField()
    image = models.ImageField(upload_to='dishes/', blank=True, null=True)
    icon = models.CharField(
        max_length=100, blank=True,
        help_text="Filename of an illustration in food/static/food/img/dishes/ "
                   "used when no real photo is uploaded."
    )
    price = models.DecimalField(max_digits=6, decimal_places=2, default=0)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='side')
    spice_level = models.CharField(max_length=12, choices=SPICE_CHOICES, default='mild')
    created_at = models.DateTimeField(auto_now_add=True)

    def spice_icons(self):
        return {'mild': '🌶️', 'medium': '🌶️🌶️', 'spicy': '🌶️🌶️🌶️', 'very_spicy': '🌶️🌶️🌶️🌶️'}.get(self.spice_level, '')

    def __str__(self):
        return self.name
