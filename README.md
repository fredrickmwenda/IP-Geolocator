#IP Geolocation & Mapping Tool

A simple Python tool that uses the free [ip-api.com](http://ip-api.com) service to fetch geolocation data (latitude, longitude, city, country, ISP, etc.) for one or multiple IP addresses, and then plots them on an interactive map using **Folium**.

---

Features
- 🌐 Fetch geolocation details of **any IP address**.
- 🖥️ Leave input blank to detect **your own IP**.
- 📌 Supports **single IP** or **multiple IPs** (comma-separated).
- 🗺️ Generates an **interactive map** with markers for each IP.
- 💾 Saves map as an HTML file (`ip_locations_map.html`) for easy sharing or viewing in a browser.

---

Requirements
- Python 3.7+
- Required libraries:
  pip install requests folium
  
  
Usage
Clone this repo or copy the script into a file, e.g. geo_locator.py.

Run the script:
python geo_locator.py
Enter one of the following when prompted:

Blank (press Enter): detect your own IP
Single IP:
8.8.8.8
Multiple IPs (comma-separated):
8.8.8.8, 1.1.1.1, 208.67.222.222
Open the generated map:
ip_locations_map.html
The map will open in your browser, showing markers for each IP.

Example Output
Example JSON response from ip-api.com for 8.8.8.8:
{
  "status": "success",
  "country": "United States",
  "countryCode": "US",
  "region": "CA",
  "regionName": "California",
  "city": "Mountain View",
  "zip": "94043",
  "lat": 37.422,
  "lon": -122.084,
  "timezone": "America/Los_Angeles",
  "isp": "Google LLC",
  "org": "Google LLC",
  "as": "AS15169 Google LLC",
  "query": "8.8.8.8"
}

Project Structure
project/
 ├── geo_locator.py          # Main script
 ├── ip_locations_map.html  # Generated interactive map
 └── README.md              # Project documentation

NB:
The tool uses the free ip-api.com service, which allows up to 45 requests per minute.
If you need more features (like bulk queries, SSL, or higher limits), consider their Pro plan.
The generated map is interactive: you can zoom, pan, and click markers to see details.
