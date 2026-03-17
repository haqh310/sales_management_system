from django.contrib import admin
from .models import Shop, Group

class GroupAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'user') 

    ordering = ('-id',) 



class ShopAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'profile', 'group', 'status') 

    ordering = ('-id',) 

admin.site.register(Shop, ShopAdmin)
admin.site.register(Group, GroupAdmin)
