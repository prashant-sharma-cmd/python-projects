from django.contrib import admin
from .models import Items

class Restaurant(admin.ModelAdmin):
    list_display = ('meal', 'status')
    search_fields = ('meal', 'ingredients')
    list_filter = ('status',)


admin.site.register(Items, Restaurant)

