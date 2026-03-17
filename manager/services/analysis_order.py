from django.db.models.functions import TruncDate, Coalesce
from django.db.models import Sum, Count, Q, F, DecimalField, ExpressionWrapper
from django.utils import timezone
from orders.models import Order
from manager.models import Analysis

def update_analysis_data(startDate, endDate):
    list_analysis = Order.objects.filter(
            created_at__date__range=(startDate, endDate)  
        ).annotate(
            day=TruncDate('created_at', tzinfo=timezone.get_current_timezone())
        ).values('day').annotate(
            revenue=Coalesce(
                Sum('total_amount', filter=Q(status='AWAITING_SHIPMENT') | Q(status='AWAITING_COLLECTION') | Q(status='IN_TRANSIT') | Q(status='DELIVERED') | Q(status='COMPLETED')),
                0.0, output_field=DecimalField()
            ),
            total_orders=Coalesce(
                Count('id', filter=~Q(status='ON_HOLD')),
                0, output_field=DecimalField()
            ), 
        ).annotate(
            # Dùng ExpressionWrapper để bọc phép tính và định nghĩa kiểu dữ liệu trả về
            profit=ExpressionWrapper(
                F('revenue') -  (F('total_orders') * 20),
                output_field=DecimalField()
            )
        ).order_by('-day')
    
    for record in list_analysis:
        Analysis.objects.update_or_create(
            date=record["day"],
            defaults={
                "total_orders": record["total_orders"],
                "revenue": record["revenue"],
                "profit": record["revenue"] - (record["total_orders"] * 20),
            }
        )

def analyze_order_by_day(startDate, endDate):
    analysis = Order.objects.filter(
            created_at__date__range=(startDate, endDate)
        ).annotate(
            day=TruncDate('created_at', tzinfo=timezone.get_current_timezone())
        ).values('day').annotate(
            revenue=Coalesce(
                Sum('total_amount', filter=Q(status='AWAITING_SHIPMENT') | Q(status='AWAITING_COLLECTION') | Q(status='IN_TRANSIT') | Q(status='DELIVERED') | Q(status='COMPLETED')),
                0.0, output_field=DecimalField()
            ),
            total_orders=Coalesce(
                Count('id', filter=~Q(status='ON_HOLD')),
                0, output_field=DecimalField()
            ), 
            orders_cancelled=Coalesce(
                Count('id', filter=Q(status='CANCELLED')),
                0, output_field=DecimalField()
            )
        ).annotate(
            # Dùng ExpressionWrapper để bọc phép tính và định nghĩa kiểu dữ liệu trả về
            profit=ExpressionWrapper(
                F('revenue') -  (F('total_orders') * 20),
                output_field=DecimalField()
            )
        ).order_by('day')
    
    return analysis

def analyze_orders():
    analysis = Order.objects.annotate(
            day=TruncDate('created_at', tzinfo=timezone.get_current_timezone())
        ).values('day').annotate(
            revenue=Coalesce(
                Sum('total_amount', filter=Q(status='AWAITING_SHIPMENT') | Q(status='AWAITING_COLLECTION') | Q(status='IN_TRANSIT') | Q(status='DELIVERED') | Q(status='COMPLETED')),
                0.0, output_field=DecimalField()
            ),
            total_orders=Coalesce(
                Count('id', filter=~Q(status='ON_HOLD')),
                0, output_field=DecimalField()
            ), 
            orders_cancelled=Coalesce(
                Count('id', filter=Q(status='CANCELLED')),
                0, output_field=DecimalField()
            )
        ).annotate(
            # Dùng ExpressionWrapper để bọc phép tính và định nghĩa kiểu dữ liệu trả về
            profit=ExpressionWrapper(
                F('revenue') -  (F('total_orders') * 20),
                output_field=DecimalField()
            )
        ).order_by('-day')
    
    return analysis