import requests
import folium

def get_geolocation(ip_address=""):
    """
    Fetch geolocation data for an IP using ip-api.com free API.
    If no IP is provided, it fetches your own IP's location.
    """
    if ip_address:
        url = f"http://ip-api.com/json/{ip_address}"
    else:
        url = "http://ip-api.com/json/"
    
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        return {"status": "fail", "message": str(e)}

def plot_multiple_locations(ip_list, output_file="ip_locations_map.html"):
    """
    Plot multiple IP addresses on a map and save as HTML.
    """
    # Start with a world map
    location_map = folium.Map(location=[20, 0], zoom_start=2)

    for ip in ip_list:
        geo_data = get_geolocation(ip)
        if geo_data.get("status") == "success":
            lat = geo_data.get("lat")
            lon = geo_data.get("lon")
            city = geo_data.get("city", "Unknown City")
            country = geo_data.get("country", "Unknown Country")
            ip_addr = geo_data.get("query", ip)

            # Add marker for each IP
            folium.Marker(
                [lat, lon],
                popup=f"{ip_addr}\n{city}, {country}",
                tooltip=f"{ip_addr}"
            ).add_to(location_map)
        else:
            print(f"❌ Failed to get location for {ip}")

    # Save map
    location_map.save(output_file)
    print(f"✅ Map with {len(ip_list)} IP(s) saved as {output_file}")

if __name__ == "__main__":
    # Ask user for input
    user_input = input("Enter an IP address (or multiple, separated by commas). Leave blank for your own IP: ").strip()
    
    if user_input == "":
        ip_addresses = [""]
    else:
        ip_addresses = [ip.strip() for ip in user_input.split(",")]

    plot_multiple_locations(ip_addresses)

