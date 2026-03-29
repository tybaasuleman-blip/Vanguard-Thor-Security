import requests

def get_ip_intelligence(ip_address):  # <--- Check this name!
    try:
        response = requests.get(f"http://ip-api.com/json/{ip_address}")
        return response.json()
    except Exception as e:
        return {"error": str(e)}