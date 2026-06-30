from django.contrib import admin
from .models import Dish

@admin.register(Dish)
class DishAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'spice_level', 'created_at')
    list_filter = ('category', 'spice_level')
    search_fields = ('name', 'ingredients')

