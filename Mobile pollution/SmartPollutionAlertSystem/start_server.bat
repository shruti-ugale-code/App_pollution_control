@echo off
title Smart Pollution Alert System
echo ========================================
echo 🌍 Smart Pollution Alert System
echo ========================================
echo.

echo Starting backend server...
echo Server will be available at: http://127.0.0.1:5000
echo Web dashboard: Open web_dashboard.html in your browser
echo.

cd backend
python app.py

pause