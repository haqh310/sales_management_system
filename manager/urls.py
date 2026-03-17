from django.urls import path
from . import views

urlpatterns = [
    path("dashboard/", views.dashboard_view, name="manager_dashboard"),
    path("analysis_orders/", views.analysis_orders_view, name="analysis_orders"),
    path("analysis/<slug:day>/", views.analysis_by_day_view, name="analysis_by_day"),
]