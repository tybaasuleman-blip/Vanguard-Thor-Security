@mcp.tool()
def identify_target_location(ip: str) -> str:
    """Detects if an IP is a Mobile Phone, VPN, or Home Computer."""
    try:
        # We query the API for specific 'Mobile' and 'Proxy' flags
        url = f"http://ip-api.com/json/{ip}?fields=status,message,country,city,isp,mobile,proxy,hosting"
        data = requests.get(url, timeout=5).json()
        
        if data.get("status") == "fail": return f"Error: {data.get('message')}"
        
        # Logic to explain the device type
        connection_type = "🏠 Home/Office Wi-Fi"
        if data.get("mobile"): connection_type = "📱 Mobile Data (4G/5G/LTE)"
        if data.get("proxy"): connection_type = "🛡️ VPN or Proxy Server"
        if data.get("hosting"): connection_type = "🖥️ Data Center / Server"

        return (f"--- TARGET INTEL ---\n"
                f"Connection Type: {connection_type}\n"
                f"Location: {data.get('city')}, {data.get('country')}\n"
                f"Provider: {data.get('isp')}")
    except Exception as e: return f"Geo Error: {str(e)}"