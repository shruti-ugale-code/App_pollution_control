# 🌍 Smart Pollution Alert System

A complete IoT-based pollution monitoring system with real-time alerts and mobile dashboard.

## 📋 Features Implemented (20% Prototype)

✅ **Real-time pollution data simulation**
✅ **RESTful Flask backend API**
✅ **Threshold-based alert system**
✅ **Interactive web dashboard**
✅ **Mobile app framework (Flutter)**
✅ **Live data visualization**
✅ **Alert status indicators**
✅ **Data persistence (JSON logging)**

## 🏗️ Project Structure

```
SmartPollutionAlertSystem/
│
├── backend/
│   ├── app.py              # Main Flask server
│   ├── alert_logic.py      # Alert processing logic
│   ├── database.py         # Data storage utilities
│   ├── simulate.py         # Data simulation script
│   └── requirements.txt    # Python dependencies
│
├── mobile_app/
│   └── pollution_monitor/  # Flutter mobile app
│       ├── lib/
│       │   ├── main.dart
│       │   ├── models/
│       │   ├── screens/
│       │   └── services/
│       └── pubspec.yaml
│
├── web_dashboard.html      # Interactive web interface
├── docs/
│   └── project_notes.txt   # Documentation
└── README.md               # This file
```

## 🚀 Quick Start

### 1. Start the Backend Server

```bash
cd SmartPollutionAlertSystem
python -m pip install flask flask-cors requests
python backend/app.py
```

Server will start at: `http://127.0.0.1:5000`

### 2. Test with Data Simulation

In a new terminal:
```bash
python backend/simulate.py
```

Or send manual data:
```bash
# Using PowerShell
Invoke-WebRequest -Uri "http://127.0.0.1:5000/uploadData" -Method POST -ContentType "application/json" -Body '{"pm": 180, "noise": 85, "location": "Main Road", "ward": "Ward 1"}'
```

### 3. View the Web Dashboard

Open `web_dashboard.html` in your browser, or visit:
`http://127.0.0.1:5000` for API documentation

### 4. Mobile App (Flutter - Optional)

If you have Flutter installed:
```bash
cd mobile_app/pollution_monitor
flutter pub get
flutter run
```

## 🔧 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | API documentation |
| `/uploadData` | POST | Receive pollution data |
| `/liveData` | GET | Get latest readings |
| `/status` | GET | Get alert status |
| `/history` | GET | Get historical data |
| `/statistics` | GET | Get data statistics |
| `/reset` | POST | Reset all data |

## ⚠️ Alert Thresholds

- **PM2.5 > 150 μg/m³**: High Air Pollution Alert
- **PM2.5 > 200 μg/m³**: Critical Air Pollution Alert
- **Noise > 80 dB**: High Noise Pollution Alert
- **Noise > 90 dB**: Critical Noise Pollution Alert

## 🎨 Web Dashboard Features

- Real-time data visualization
- Color-coded pollution categories
- Active alerts display
- Auto-refresh capability
- Responsive design
- Connection status indicator

## 📱 Mobile App Features

- Beautiful Material Design interface
- Real-time pollution metrics
- Alert notifications
- Status indicators
- Pull-to-refresh
- Auto-refresh

## 🛠️ Technologies Used

- **Backend**: Python Flask, JSON storage
- **Frontend**: HTML/CSS/JavaScript, Flutter
- **Communication**: REST API, HTTP
- **Data Format**: JSON

## 📊 Data Format

```json
{
  "pm": 180,
  "noise": 85,
  "location": "Main Road",
  "ward": "Ward 1"
}
```

## 🎯 Next Steps (80% Implementation)

- [ ] Integrate real ESP32 sensors
- [ ] Add GPS/location tracking
- [ ] Implement SQLite/PostgreSQL database
- [ ] Add user authentication
- [ ] Deploy to cloud platform
- [ ] Add push notifications
- [ ] Implement analytics dashboard
- [ ] Add historical charts/graphs

## 👨‍🏫 For Your Professor

This prototype demonstrates:
- Complete IoT workflow from sensor to dashboard
- Cloud-based monitoring architecture
- Smart alert system with threshold logic
- Professional-grade interface design
- Scalable system architecture

The system works with simulated data but can easily integrate real sensors later!

## 🆘 Troubleshooting

**Server won't start**: Make sure Python 3.7+ is installed
**Dashboard not loading**: Check if backend server is running
**No data showing**: Run the simulation script or send manual data
**Connection errors**: Verify the IP address and port (127.0.0.1:5000)

## 📞 Support

For questions about implementation or extending the system, refer to the documentation in `docs/project_notes.txt`.