import requests

API_URL = "https://api2.massauto.work/api/v1/shops"

TOKEN = "Bearer eyJhbGciOiJIUzI1NiJ9.eyJzdWIiOiIyMDI1d2luIiwiaWF0IjoxNzczNDY5Nzk1fQ.H9FIkqlP6IdJf7_q8hnUfD_xQwCb2tnp2IqNhiae6zo"

def fetch_shops():
    headers = {
        "Authorization": TOKEN
    }
    response = requests.get(API_URL, headers=headers)
    
    if response.status_code == 200:
        return response.json()
    else:
        return {"error": "Failed to fetch shops"}