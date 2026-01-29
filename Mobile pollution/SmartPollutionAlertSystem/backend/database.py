"""
Database Module
Handles data storage and retrieval for pollution readings
"""

import json
import os
from datetime import datetime

DATA_FILE = "pollution_data.json"
HISTORY_FILE = "data_history.json"

def save_current_data(data):
    """
    Save current pollution data to JSON file
    
    Args:
        data (dict): Pollution data dictionary
    """
    try:
        # Add timestamp
        data_with_timestamp = data.copy()
        data_with_timestamp["timestamp"] = datetime.now().isoformat()
        
        with open(DATA_FILE, "w") as file:
            json.dump(data_with_timestamp, file, indent=2)
        return True
    except Exception as e:
        print(f"Error saving data: {e}")
        return False

def load_current_data():
    """
    Load current pollution data from JSON file
    
    Returns:
        dict: Current pollution data or empty dict if file doesn't exist
    """
    try:
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, "r") as file:
                return json.load(file)
        return {}
    except Exception as e:
        print(f"Error loading data: {e}")
        return {}

def save_to_history(data):
    """
    Append pollution data to history file
    
    Args:
        data (dict): Pollution data dictionary
    """
    try:
        # Add timestamp
        data_with_timestamp = data.copy()
        data_with_timestamp["timestamp"] = datetime.now().isoformat()
        
        history = []
        if os.path.exists(HISTORY_FILE):
            with open(HISTORY_FILE, "r") as file:
                try:
                    history = json.load(file)
                except:
                    history = []
        
        history.append(data_with_timestamp)
        
        # Keep only last 1000 records to prevent file from growing too large
        if len(history) > 1000:
            history = history[-1000:]
        
        with open(HISTORY_FILE, "w") as file:
            json.dump(history, file, indent=2)
        return True
    except Exception as e:
        print(f"Error saving to history: {e}")
        return False

def load_history(limit=50):
    """
    Load historical pollution data
    
    Args:
        limit (int): Maximum number of records to return
        
    Returns:
        list: Historical pollution data
    """
    try:
        if os.path.exists(HISTORY_FILE):
            with open(HISTORY_FILE, "r") as file:
                history = json.load(file)
                return history[-limit:]  # Return most recent records
        return []
    except Exception as e:
        print(f"Error loading history: {e}")
        return []

def get_statistics():
    """
    Calculate basic statistics from historical data
    
    Returns:
        dict: Statistical summary
    """
    try:
        history = load_history(100)  # Last 100 readings
        if not history:
            return {}
        
        pm_values = [record.get("pm", 0) for record in history if "pm" in record]
        noise_values = [record.get("noise", 0) for record in history if "noise" in record]
        
        if not pm_values or not noise_values:
            return {}
        
        return {
            "total_readings": len(history),
            "avg_pm": round(sum(pm_values) / len(pm_values), 2),
            "avg_noise": round(sum(noise_values) / len(noise_values), 2),
            "max_pm": max(pm_values),
            "min_pm": min(pm_values),
            "max_noise": max(noise_values),
            "min_noise": min(noise_values),
            "last_updated": history[-1].get("timestamp", "Unknown")
        }
    except Exception as e:
        print(f"Error calculating statistics: {e}")
        return {}