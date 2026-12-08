from django.contrib import admin
from .models import Restaurant


@admin.register(Restaurant)
class RestaurantAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'address',
        'michelin_stars',
        'rating',
        'cuisine'
    )
    search_fields = ('address', 'cuisine')
    list_filter = ('michelin_stars', 'cuisine')
    ordering = ('id',)