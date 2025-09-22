
from django.contrib import admin
from .models import MenuItem

@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'is_signature')
    list_filter = ('is_signature',)
    search_fields = ('name', 'description')
