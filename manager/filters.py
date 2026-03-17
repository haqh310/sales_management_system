import django_filters
from django import forms
from datetime import timedelta, datetime, time
from django.utils import timezone
from orders.models import Order

class DateFilter(django_filters.FilterSet):
    CSS_CLASSES = "w-full px-4 py-2 rounded-lg bg-slate-100 border border-slate-600 focus:border-blue-500 focus:ring focus:ring-blue-500"
    startDate = django_filters.DateFilter(field_name='created_at__date',
                                           lookup_expr='gte', 
                                           label="From Date", 
                                           widget=forms.DateInput(attrs={'type': 'date', 'class': CSS_CLASSES}),
                                           )

    endDate = django_filters.DateFilter(field_name='created_at__date',
                                        lookup_expr='lte',
                                        label="To Date",
                                        widget=forms.DateInput(attrs={'type': 'date', 'class': CSS_CLASSES}),
                                        )

    class Meta:
        model = Order
        fields = []

    def __init__(self, data=None,*args, **kwargs):
        if data is not None:
            data = data.copy()
        else:
            data = {}
        today = timezone.localtime(timezone.now()).date()
        
        if not data.get('startDate'):
            data['startDate'] = today - timedelta(days=6)

        if not data.get('endDate'):
            data['endDate'] = today
        super().__init__(data, *args, **kwargs)