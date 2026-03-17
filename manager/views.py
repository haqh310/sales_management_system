from django.shortcuts import render
from django.utils import timezone
from django.contrib.auth.decorators import login_required
from django.db.models.functions import TruncDate, Coalesce
from django.db.models import Sum, Count, Q, F, DecimalField, ExpressionWrapper
from django.core.paginator import Paginator

from datetime import timedelta, date
from orders.models import Order
from .filters import DateFilter
from .services.analysis_order import analyze_orders, analyze_order_by_day

@login_required
def dashboard_view(request):
    today = date.today()
    analysis_today = analyze_order_by_day(today, today)
    data = list(analysis_today)
    if data is None or len(data) == 0:
        data.append({
            "total_orders": 0,
            "revenue": 0,
            "profit": 0,
            "orders_cancelled": 0,
            "refund_rate": 0.0
        })
    else:
        data[0]["refund_rate"] = data[0]["orders_cancelled"]/ data[0]["total_orders"] * 100 if data[0]["total_orders"] > 0 else 0

    analysis_30_ago = analyze_order_by_day(today - timedelta(days=30), today)
    data_30_ago = list(analysis_30_ago)
    revenue_chart = {
        "labels": [record["day"].strftime("%d-%m") for record in data_30_ago],
        "data": [float(record["revenue"]) for record in data_30_ago]
    }

    profit_chart = {
        "labels": [record["day"].strftime("%d-%m") for record in data_30_ago],
        "data": [float(record["profit"]) for record in data_30_ago]
    }

    context = {
        "today": today.strftime("%d-%m-%Y"),
        "data": data,
        "revenue_chart": revenue_chart,
        "profit_chart": profit_chart
    }
    return render(request, "manager/dashboard.html", context)

@login_required
def analysis_orders_view(request):
    queryset = analyze_orders()
    date_filter = DateFilter(request.GET, queryset=queryset)

    page_number = request.GET.get('page',1)
    paginator = Paginator(date_filter.qs, 10)  # Show 10 orders per page
    page_obj = paginator.get_page(page_number)

    context = {
        "date_filter": date_filter,
        "page_obj": page_obj,
    }
    return render(request, "manager/analysis_order.html", context)


def analysis_by_day_view(request, day):
    orders = Order.objects.filter(created_at__date=day)
    analysis = (
        orders.values('shop__group__name')
        .annotate(
            total_orders=Coalesce(Count('id'), 0, output_field=DecimalField()),
            revenue=Coalesce(Sum('total_amount', filter=Q(status='AWAITING_SHIPMENT') | Q(status='AWAITING_COLLECTION') | Q(status='IN_TRANSIT') | Q(status='DELIVERED') | Q(status='COMPLETED')), 0.0, output_field=DecimalField()),
        
        ).annotate(
            profit=ExpressionWrapper(
                F('revenue') -  (F('total_orders') * 20),
                output_field=DecimalField()
            )
        )
    )
    context = {
        "analysis": analysis,
        "day": day,
    }
    return render(request, "manager/partials/analysis_by_day.html", context)