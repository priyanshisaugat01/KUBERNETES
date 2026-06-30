from django.shortcuts import render
from .models import Dish

def dish_list(request):
    dishes = Dish.objects.all().order_by('category', 'name')
    categories = Dish.CATEGORY_CHOICES
    return render(request, 'food/dish_list.html', {'dishes': dishes, 'categories': categories})
