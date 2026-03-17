from django.contrib import admin

from .models import Analysis   

class AnalysisAdmin(admin.ModelAdmin):
    list_display = ('id', 'date', 'total_orders','profit')

    ordering = ('-id',) 

admin.site.register(Analysis, AnalysisAdmin)