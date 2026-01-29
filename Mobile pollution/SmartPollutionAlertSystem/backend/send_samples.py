import requests
import time

def send_sample_data():
    """Send sample pollution data to test the system"""
    
    samples = [
        {"pm": 45, "noise": 55, "location": "City Park", "ward": "Ward 3"},      # Good
        {"pm": 85, "noise": 65, "location": "Residential Area", "ward": "Ward 7"}, # Moderate
        {"pm": 160, "noise": 82, "location": "Main Road", "ward": "Ward 1"},      # Unhealthy + Alert
        {"pm": 220, "noise": 95, "location": "Industrial Zone", "ward": "Ward 2"}, # Hazardous + Critical
        {"pm": 120, "noise": 70, "location": "School Zone", "ward": "Ward 4"},    # Moderate
    ]
    
    print("📤 Sending sample pollution data...")
    print("=" * 40)
    
    for i, sample in enumerate(samples, 1):
        try:
            response = requests.post(
                "http://127.0.0.1:5000/uploadData",
                json=sample,
                timeout=5
            )
            
            if response.status_code == 200:
                result = response.json()
                print(f"✅ Sample {i}: {sample['location']}")
                print(f"   PM: {sample['pm']}μg/m³ | Noise: {sample['noise']}dB")
                print(f"   Status: {result['message']}")
                print()
            else:
                print(f"❌ Error sending sample {i}: {response.status_code}")
                
        except requests.exceptions.RequestException as e:
            print(f"❌ Connection error: {e}")
            print("⚠️  Make sure the server is running!")
            return
            
        time.sleep(2)  # Wait between samples
    
    print("🎉 All sample data sent successfully!")
    print("📊 Check your dashboard for updates!")

if __name__ == "__main__":
    send_sample_data()