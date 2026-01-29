"""
Pollution Data Simulator
Generates realistic dummy pollution data for testing the system
"""

import requests
import random
import time
import json
from datetime import datetime

# Server configuration
SERVER_URL = "http://127.0.0.1:5000"
UPLOAD_ENDPOINT = f"{SERVER_URL}/uploadData"

# Sample locations for realistic data
LOCATIONS = [
    {"name": "Main Road Junction", "ward": "Ward 1"},
    {"name": "Industrial Area Gate", "ward": "Ward 2"},
    {"name": "City Park Entrance", "ward": "Ward 3"},
    {"name": "School Zone", "ward": "Ward 4"},
    {"name": "Hospital Area", "ward": "Ward 5"},
    {"name": "Market Square", "ward": "Ward 6"},
    {"name": "Residential Colony", "ward": "Ward 7"},
    {"name": "Bus Stand", "ward": "Ward 8"}
]

def generate_realistic_pm():
    """Generate realistic PM2.5 values based on time and conditions"""
    hour = datetime.now().hour
    
    # Base values vary by time of day
    if 6 <= hour <= 9:  # Morning rush hour
        base_min, base_max = 120, 200
    elif 17 <= hour <= 20:  # Evening rush hour
        base_min, base_max = 140, 220
    elif 22 <= hour <= 5:  # Night time (lower pollution)
        base_min, base_max = 40, 100
    else:  # Day time
        base_min, base_max = 80, 160
    
    # Add some randomness
    return random.randint(base_min, base_max)

def generate_realistic_noise():
    """Generate realistic noise values based on time and location"""
    hour = datetime.now().hour
    
    # Base noise levels vary by time
    if 6 <= hour <= 9 or 17 <= hour <= 20:  # Rush hours
        base_min, base_max = 75, 95
    elif 22 <= hour <= 6:  # Night time (quieter)
        base_min, base_max = 45, 70
    else:  # Day time
        base_min, base_max = 60, 85
    
    # Add some randomness
    return random.randint(base_min, base_max)

def simulate_normal_day():
    """Simulate a normal day with varying pollution levels"""
    print("🌱 Starting normal day simulation...")
    print("=" * 50)
    
    try:
        for cycle in range(50):  # Run for 50 cycles
            # Select random location
            location = random.choice(LOCATIONS)
            
            # Generate data
            data = {
                "pm": generate_realistic_pm(),
                "noise": generate_realistic_noise(),
                "location": location["name"],
                "ward": location["ward"],
                "cycle": cycle + 1
            }
            
            # Send to server
            try:
                response = requests.post(UPLOAD_ENDPOINT, json=data, timeout=5)
                
                if response.status_code == 200:
                    result = response.json()
                    print(f"✅ Cycle {data['cycle']:2d} | {data['location'][:15]:15s} | "
                          f"PM: {data['pm']:3d} | Noise: {data['noise']:2d}dB | "
                          f"Status: {result['message']}")
                else:
                    print(f"❌ Error: {response.status_code} - {response.text}")
                    
            except requests.exceptions.RequestException as e:
                print(f"❌ Connection error: {e}")
                print("⚠️  Make sure the Flask server is running!")
                return
            
            # Wait before next reading (5 seconds for demo, can be adjusted)
            time.sleep(5)
            
    except KeyboardInterrupt:
        print("\n⏹️  Simulation stopped by user")

def simulate_emergency_scenario():
    """Simulate emergency/high pollution scenario"""
    print("🚨 Starting emergency scenario simulation...")
    print("=" * 50)
    
    try:
        for cycle in range(20):
            # Emergency scenario - high pollution
            location = LOCATIONS[1]  # Industrial Area
            
            # Very high pollution values
            data = {
                "pm": random.randint(200, 300),  # Critical levels
                "noise": random.randint(85, 110),  # High noise
                "location": location["name"],
                "ward": location["ward"],
                "scenario": "EMERGENCY",
                "cycle": cycle + 1
            }
            
            try:
                response = requests.post(UPLOAD_ENDPOINT, json=data, timeout=5)
                
                if response.status_code == 200:
                    print(f"🚨 EMERGENCY | Cycle {data['cycle']:2d} | "
                          f"PM: {data['pm']:3d}μg/m³ | Noise: {data['noise']:3d}dB | "
                          f"Ward: {data['ward']}")
                else:
                    print(f"❌ Error: {response.status_code}")
                    
            except requests.exceptions.RequestException as e:
                print(f"❌ Connection error: {e}")
                return
            
            time.sleep(3)  # Faster updates for emergency
            
    except KeyboardInterrupt:
        print("\n⏹️  Emergency simulation stopped")

def simulate_improving_conditions():
    """Simulate conditions gradually improving"""
    print("🌤️  Starting improving conditions simulation...")
    print("=" * 50)
    
    try:
        pm_value = 180  # Start with high pollution
        noise_value = 85
        
        for cycle in range(30):
            # Gradually reduce pollution
            pm_value = max(40, pm_value - random.randint(2, 8))
            noise_value = max(45, noise_value - random.randint(1, 3))
            
            location = LOCATIONS[6]  # Residential area
            
            data = {
                "pm": pm_value,
                "noise": noise_value,
                "location": location["name"],
                "ward": location["ward"],
                "scenario": "IMPROVING",
                "cycle": cycle + 1
            }
            
            try:
                response = requests.post(UPLOAD_ENDPOINT, json=data, timeout=5)
                
                if response.status_code == 200:
                    trend = "📉 IMPROVING" if cycle > 0 and pm_value < 180 else "📊 STABLE"
                    print(f"✅ {trend} | Cycle {data['cycle']:2d} | "
                          f"PM: {data['pm']:3d}μg/m³ | Noise: {data['noise']:2d}dB")
                else:
                    print(f"❌ Error: {response.status_code}")
                    
            except requests.exceptions.RequestException as e:
                print(f"❌ Connection error: {e}")
                return
            
            time.sleep(4)
            
    except KeyboardInterrupt:
        print("\n⏹️  Improving conditions simulation stopped")

def manual_simulation():
    """Manual data entry mode"""
    print("✍️  Manual data entry mode")
    print("=" * 30)
    print("Enter data manually (or 'quit' to exit)")
    
    while True:
        try:
            pm = input("PM2.5 value: ")
            if pm.lower() == 'quit':
                break
                
            noise = input("Noise level (dB): ")
            if noise.lower() == 'quit':
                break
                
            location = input("Location (press Enter for default): ") or "Manual Entry"
            ward = input("Ward (press Enter for Ward 1): ") or "Ward 1"
            
            data = {
                "pm": int(pm),
                "noise": int(noise),
                "location": location,
                "ward": ward
            }
            
            response = requests.post(UPLOAD_ENDPOINT, json=data, timeout=5)
            
            if response.status_code == 200:
                print(f"✅ Data sent successfully: {response.json()['message']}")
            else:
                print(f"❌ Error: {response.status_code} - {response.text}")
                
        except ValueError:
            print("❌ Please enter valid numbers")
        except KeyboardInterrupt:
            break
            
    print("👋 Manual mode ended")

def main():
    """Main simulation menu"""
    print("🌍 Smart Pollution Alert System - Data Simulator")
    print("=" * 55)
    print("Make sure your Flask server is running at http://127.0.0.1:5000")
    print()
    
    while True:
        print("\n📋 Simulation Options:")
        print("1. 🌱 Normal day simulation (50 cycles)")
        print("2. 🚨 Emergency scenario (high pollution)")
        print("3. 🌤️  Improving conditions")
        print("4. ✍️  Manual data entry")
        print("5. 🚪 Exit")
        
        choice = input("\nSelect option (1-5): ").strip()
        
        if choice == "1":
            simulate_normal_day()
        elif choice == "2":
            simulate_emergency_scenario()
        elif choice == "3":
            simulate_improving_conditions()
        elif choice == "4":
            manual_simulation()
        elif choice == "5":
            print("👋 Goodbye!")
            break
        else:
            print("❌ Invalid option. Please try again.")

if __name__ == "__main__":
    main()