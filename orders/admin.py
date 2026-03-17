from django.contrib import admin
from .models import Order   

class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'status', 'created_at') 
    
    ordering = ('-id',) 

admin.site.register(Order, OrderAdmin)