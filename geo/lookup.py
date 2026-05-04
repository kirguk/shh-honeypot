import requests
import json


def get_geo(ip: str) -> dict:
    try:
        response = requests.get(f"http://ip-api.com/json/{ip}",timeout=3)
        data = response.json()
        return {
                "country": data.get("country","Unknown"),
                "city": data.get("city","Unknown"),
                "org": data.get("org","Unknown"),
                "lat": data.get("lat",0),
                "lon": data.get("lon",0)
                }
    except Exception:
        return {"country":"Unknown","city":"Unknown","org":"Unknown","lat":0,"lon":0}
