from django.shortcuts import render

from .forms import RestaurantForm
from .models import Restaurant


def home(request):
    form = RestaurantForm()
    if request.method == "POST":
        form = RestaurantForm(request.POST)
        if form.is_valid():
            form.save()
    restaurants = Restaurant.objects.all().order_by('id')
    return render(request, 'index.html', {
        "form": form,
        'restaurants': restaurants
    })