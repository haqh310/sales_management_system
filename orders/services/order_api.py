import requests
from datetime import datetime, timedelta
from django.utils import timezone

API_URL = "https://api2.massauto.work/api/v1/orders"

TOKEN = "Bearer eyJhbGciOiJIUzI1NiJ9.eyJzdWIiOiIyMDI1d2luIiwiaWF0IjoxNzczNDY5Nzk1fQ.H9FIkqlP6IdJf7_q8hnUfD_xQwCb2tnp2IqNhiae6zo"

def fetch_orders():
    headers = {
        "Authorization": TOKEN
    }
    today = timezone.localtime(timezone.now()).date()
    startDate = (today - timedelta(days=6)).strftime("%Y-%m-%d")
    endDate = today.strftime("%Y-%m-%d")
    params = {
        "startDate": startDate,
        "endDate": endDate
    }

    all_orders = []
    page = 0
    while True:
        params["page"] = page

        response = requests.get(API_URL, headers=headers, params=params)
 
        if response.status_code == 200:
            data = response.json()
            all_orders.extend(data.get("content", []))
            if data.get("totalPages") <= page+1:
                break
            page += 1
        else:
            break

    return {"content": all_orders}