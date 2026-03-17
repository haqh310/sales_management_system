from django.core.management.base import BaseCommand
from sale.models import Shop, Group
from sale.services.shop_api import fetch_shops

class Command(BaseCommand):

    def handle(self, *args, **kwargs):
        print("Syncing shops...")
        shops = fetch_shops()
        for item in shops:
            group, _ = Group.objects.get_or_create(name=item["groupName"])
            Shop.objects.update_or_create(
                id=item["id"],
                defaults={
                    "name": item["name"],
                    "profile": item["profile"],
                    "status": item["status"],
                    "group": group
                }
            )
        print("Shops synced successfully.")