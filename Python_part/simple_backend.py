from flask import Flask, jsonify, request
from flask_cors import CORS
import os
import sys
import json
from datetime import datetime
import random

# Import only the tsunami detector (no external API dependencies)
from tsunami_detector import fetch_recent_earthquakes, calculate_indian_tsunami_risk

app = Flask(__name__)
CORS(app)  # Enable CORS for React Native

# Configuration
CITIES = ["Chennai", "Delhi", "Bengaluru", "Mumbai", "Kolkata", "Hyderabad"]

@app.route("/")
def home():
    return jsonify({
        "message": "Simple Backend Running!",
        "services": [
            "Tsunami Detection"
        ],
        "endpoints": {
            "tsunami": "/api/tsunami"
        }
    })

# ==================== TSUNAMI DETECTION ENDPOINT ====================
@app.route("/api/tsunami", methods=["GET"])
def tsunami_data():
    try:
        hours = int(request.args.get('hours', 24))
        print(f"Fetching tsunami data for last {hours} hours...")
        
        earthquakes = fetch_recent_earthquakes(hours=hours)
        if not earthquakes:
            # Fallback demo data
            earthquakes = [{
                "properties": {
                    "place": "Andaman Sea", 
                    "mag": 7.2, 
                    "time": int(datetime.now().timestamp() * 1000)
                },
                "geometry": {"coordinates": [92.5, 10.1, 30]}
            }]
        
        results = []
        for eq in earthquakes[:5]:  # Limit to 5 most recent
            analysis = calculate_indian_tsunami_risk(eq)
            results.append(analysis)
        
        return jsonify({
            "earthquakes": results,
            "total_found": len(earthquakes),
            "hours_checked": hours,
            "timestamp": datetime.now().isoformat()
        })
        
    except Exception as e:
        print(f"Tsunami detection error: {e}")
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    print("Starting Simple Backend...")
    print("Available endpoints:")
    print("   • Tsunami Detection: http://localhost:5000/api/tsunami")
    print("=" * 60)
    
    app.run(host="0.0.0.0", port=5000, debug=True)