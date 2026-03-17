from django.core.management.base import BaseCommand
from django.db.models import Value, CharField
from django.db.models.functions import Concat
from orders.models import Order
from sale.models import Shop
from orders.services.order_api import fetch_orders
import datetime

class Command(BaseCommand):

    def handle(self, *args, **kwargs):
        print("Syncing orders...")
        orders = fetch_orders()
        for item in orders['content']:
            created_at = datetime.datetime.fromtimestamp(
                int(item["create_time"]),
                tz=datetime.timezone.utc
            )

            shop  = Shop.objects.annotate(
                search_info=Concat('profile', Value(' - '), 'name', output_field=CharField())
            ).filter(search_info__icontains=item["profile"]).first()

            Order.objects.update_or_create(
                id=item["id"],
                defaults={
                    "status": item["status"],
                    "total_amount": item["total_amount"],
                    "created_at": created_at,
                    "shop": shop,
                }
            )
        print("Orders synced successfully.")