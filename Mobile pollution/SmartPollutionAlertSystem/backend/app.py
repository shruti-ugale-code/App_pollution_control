"""
Smart Pollution Alert System - Backend API
Flask server for handling pollution data and alerts
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import json
from datetime import datetime
import os

# Import our modules
from alert_logic import check_alert, get_pollution_category, get_noise_category
from database import save_current_data, load_current_data, save_to_history, load_history, get_statistics

app = Flask(__name__)
CORS(app)  # Enable CORS for mobile app communication

# Global variable to store latest data (fallback if file system fails)
latest_data = {}

@app.route("/")
def home():
    """Health check endpoint"""
    return jsonify({
        "message": "🌍 Smart Pollution Alert System API",
        "status": "running",
        "version": "1.0",
        "endpoints": [
            "POST /uploadData",
            "GET /liveData", 
            "GET /status",
            "GET /history",
            "GET /statistics"
        ]
    })

@app.route("/uploadData", methods=["POST"])
def upload_data():
    """
    Receive pollution data from sensors/simulation
    Expected JSON format:
    {
        "pm": 180,
        "noise": 85,
        "location": "Main Road",
        "ward": "Ward 5"
    }
    """
    try:
        # Get JSON data from request
        data = request.get_json()
        
        if not data:
            return jsonify({"error": "No data provided"}), 400
        
        # Validate required fields
        required_fields = ["pm", "noise"]
        for field in required_fields:
            if field not in data:
                return jsonify({"error": f"Missing required field: {field}"}), 400
        
        # Ensure numeric values
        try:
            data["pm"] = int(data["pm"])
            data["noise"] = int(data["noise"])
        except (ValueError, TypeError):
            return jsonify({"error": "PM and noise values must be numbers"}), 400
        
        # Add server timestamp
        data["server_time"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # Store in global variable
        global latest_data
        latest_data = data
        
        # Save to persistent storage
        save_current_data(data)
        save_to_history(data)
        
        # Log the received data
        print(f"📥 Received data: PM={data['pm']}, Noise={data['noise']}, Location={data.get('location', 'Unknown')}")
        
        return jsonify({
            "message": "✅ Data received successfully",
            "received_at": data["server_time"],
            "data": {
                "pm": data["pm"],
                "noise": data["noise"],
                "location": data.get("location", "Unknown"),
                "ward": data.get("ward", "Unknown")
            }
        }), 200
        
    except Exception as e:
        print(f"❌ Error processing data: {e}")
        return jsonify({"error": "Internal server error"}), 500

@app.route("/liveData", methods=["GET"])
def live_data():
    """Get the latest pollution data"""
    try:
        # Try to load from file first, fallback to global variable
        data = load_current_data()
        if not data and latest_data:
            data = latest_data
        
        if not data:
            return jsonify({"message": "No data available yet"}), 404
        
        # Add categories for better visualization
        data["pm_category"] = get_pollution_category(data.get("pm", 0))
        data["noise_category"] = get_noise_category(data.get("noise", 0))
        
        return jsonify(data), 200
        
    except Exception as e:
        print(f"❌ Error retrieving live data: {e}")
        return jsonify({"error": "Internal server error"}), 500

@app.route("/status", methods=["GET"])
def status():
    """Get current alert status based on pollution levels"""
    try:
        # Get latest data
        data = load_current_data()
        if not data and latest_data:
            data = latest_data
            
        if not data:
            return jsonify({
                "status": "NO_DATA",
                "message": "⚠️ No pollution data available",
                "overall_level": "UNKNOWN"
            }), 200
        
        # Check for alerts
        pm_value = data.get("pm", 0)
        noise_value = data.get("noise", 0)
        alert_info = check_alert(pm_value, noise_value)
        
        # Add current readings to response
        response = {
            "current_readings": {
                "pm": pm_value,
                "noise": noise_value,
                "pm_category": get_pollution_category(pm_value),
                "noise_category": get_noise_category(noise_value),
                "location": data.get("location", "Unknown"),
                "ward": data.get("ward", "Unknown"),
                "timestamp": data.get("server_time", "Unknown")
            }
        }
        
        # Merge with alert information
        response.update(alert_info)
        
        return jsonify(response), 200
        
    except Exception as e:
        print(f"❌ Error checking status: {e}")
        return jsonify({"error": "Internal server error"}), 500

@app.route("/history", methods=["GET"])
def get_history():
    """Get historical pollution data"""
    try:
        # Get limit parameter (default 50, max 100)
        limit = min(int(request.args.get("limit", 50)), 100)
        
        history = load_history(limit)
        
        if not history:
            return jsonify({"message": "No historical data available"}), 404
        
        # Add categories to each record
        for record in history:
            record["pm_category"] = get_pollution_category(record.get("pm", 0))
            record["noise_category"] = get_noise_category(record.get("noise", 0))
        
        return jsonify({
            "count": len(history),
            "records": history
        }), 200
        
    except Exception as e:
        print(f"❌ Error retrieving history: {e}")
        return jsonify({"error": "Internal server error"}), 500

@app.route("/statistics", methods=["GET"])
def get_stats():
    """Get pollution statistics"""
    try:
        stats = get_statistics()
        
        if not stats:
            return jsonify({"message": "Insufficient data for statistics"}), 404
        
        return jsonify(stats), 200
        
    except Exception as e:
        print(f"❌ Error retrieving statistics: {e}")
        return jsonify({"error": "Internal server error"}), 500

@app.route("/reset", methods=["POST"])
def reset_data():
    """Reset all stored data (for testing purposes)"""
    try:
        global latest_data
        latest_data = {}
        
        # Clear files
        if os.path.exists("pollution_data.json"):
            os.remove("pollution_data.json")
        if os.path.exists("data_history.json"):
            os.remove("data_history.json")
        
        return jsonify({"message": "✅ All data reset successfully"}), 200
        
    except Exception as e:
        print(f"❌ Error resetting data: {e}")
        return jsonify({"error": "Internal server error"}), 500

if __name__ == "__main__":
    print("🚀 Starting Smart Pollution Alert System...")
    print("📍 Server running at: http://127.0.0.1:5000")
    print("📊 API Documentation: Visit http://127.0.0.1:5000/")
    app.run(debug=True, host='0.0.0.0', port=5000)