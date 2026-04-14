from django.shortcuts import render

# Create your views here.
import random
from django.http import JsonResponse
from django.shortcuts import render

# This is your ingredient database
sandwich_ingredients = {
    "bread": ["ciabatta", "baguette", "sourdough"],
    "protein": ["chicken", "beef", "tofu"],
    "sauce": ["mayo", "mustard", "chili sauce"],
    "extras": ["lettuce", "pickles", "cheese"]
}

alcoholic_drinks = {
    "spirit": ["vodka", "rum", "gin"],
    "mixer": ["cola", "orange juice", "tonic"],
    "garnish": ["lime", "mint", "lemon"]
}

def roll_alcoholic(request):
    return JsonResponse(roll(alcoholic_drinks))

# This function picks 1 random item from each category
def roll(data):
    return {k: random.choice(v) for k, v in data.items()}

# This shows your homepage
def home(request):
    return render(request, "index.html")

# This returns random sandwich as JSON
def roll_sandwich(request):
    return JsonResponse(roll(sandwich_ingredients))