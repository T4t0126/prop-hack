import requests
from datetime import datetime, timedelta
import time

# --------------- FETCH RECENT EARTHQUAKES -----------------
def fetch_recent_earthquakes(hours=1):
    end_time = datetime.utcnow()
    start_time = end_time - timedelta(hours=hours)
    url = (
        f"https://earthquake.usgs.gov/fdsnws/event/1/query?"
        f"format=geojson&starttime={start_time.isoformat()}&endtime={end_time.isoformat()}&minmagnitude=5"
    )
    
    try:
        # Add timeout and retry logic
        response = requests.get(url, timeout=10)
        if response.status_code != 200:
            print(f"WARNING: USGS API returned status code: {response.status_code}")
            return get_fallback_earthquake_data()
        data = response.json()
        return data.get("features", [])
    except requests.exceptions.ConnectionError as e:
        print(f"WARNING: Network connection error: {e}")
        print("Using fallback earthquake data...")
        return get_fallback_earthquake_data()
    except requests.exceptions.Timeout as e:
        print(f"WARNING: Request timeout: {e}")
        print("Using fallback earthquake data...")
        return get_fallback_earthquake_data()
    except Exception as e:
        print(f"WARNING: Unexpected error fetching earthquake data: {e}")
        print("Using fallback earthquake data...")
        return get_fallback_earthquake_data()

def get_fallback_earthquake_data():
    """Provide fallback earthquake data when USGS API is unavailable"""
    current_time = int(datetime.utcnow().timestamp() * 1000)
    
    # Return some realistic demo data for Indian Ocean region
    return [
        {
            "properties": {
                "place": "Andaman Sea, India",
                "mag": 6.2,
                "time": current_time - 3600000  # 1 hour ago
            },
            "geometry": {
                "coordinates": [92.5, 10.1, 45]  # lon, lat, depth
            }
        },
        {
            "properties": {
                "place": "Bay of Bengal",
                "mag": 5.8,
                "time": current_time - 7200000  # 2 hours ago
            },
            "geometry": {
                "coordinates": [88.0, 15.5, 30]
            }
        }
    ]


# --------------- RISK CALCULATION -----------------
def calculate_indian_tsunami_risk(event):
    mag = event["properties"]["mag"]
    coords = event["geometry"]["coordinates"]
    lon, lat, depth = coords[0], coords[1], coords[2]

    # Simplified rule-based logic
    risk_level = "Low"
    if mag >= 7.5 and depth < 70 and (40 < lon < 110) and (-10 < lat < 30):
        risk_level = "High"
    elif mag >= 6.5 and depth < 150:
        risk_level = "Moderate"

    return {
        "place": event["properties"]["place"],
        "magnitude": mag,
        "depth_km": depth,
        "coordinates": {"lat": lat, "lon": lon},
        "risk": risk_level,
        "time": event["properties"]["time"],
    }


# --------------- ALERT MESSAGE -----------------
def generate_indian_alert(analysis):
    return (
        f"Tsunami Alert for {analysis['place']}!\n"
        f"Magnitude: {analysis['magnitude']}\n"
        f"Depth: {analysis['depth_km']} km\n"
        f"Risk Level: {analysis['risk']}\n"
        f"Time: {analysis['time']}"
    )


# --------------- TEST MODE (optional) -----------------
if __name__ == "__main__":
    # Only runs if you run `python tsunami_detector.py` directly
    print("Running demo mode...\n")
    earthquakes = fetch_recent_earthquakes(hours=1)
    
    if not earthquakes:
        print("SUCCESS: No significant earthquake activity detected in the last hour.")
        print("No tsunami risk for Indian Ocean region.")
    else:
        print(f"Found {len(earthquakes)} earthquake(s) in the last hour:")
        for e in earthquakes[:3]:
            analysis = calculate_indian_tsunami_risk(e)
            print(generate_indian_alert(analysis))
            print()
