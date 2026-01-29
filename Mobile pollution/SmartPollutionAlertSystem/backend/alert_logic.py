"""
Alert Logic Module
Handles pollution threshold checking and alert generation
"""

def check_alert(pm_value, noise_value):
    """
    Check pollution values against thresholds and generate appropriate alerts
    
    Args:
        pm_value (int): PM2.5 concentration in μg/m³
        noise_value (int): Noise level in dB
        
    Returns:
        dict: Alert information containing status and message
    """
    alerts = []
    
    # PM2.5 Alert Logic
    if pm_value > 200:
        alerts.append({
            "type": "CRITICAL_AIR_POLLUTION",
            "level": "CRITICAL",
            "message": f"🚨 CRITICAL Air Pollution Alert! PM2.5 level at {pm_value}μg/m³",
            "recommendation": "Immediate action required - Possible industrial emission or fire"
        })
    elif pm_value > 150:
        alerts.append({
            "type": "HIGH_AIR_POLLUTION",
            "level": "HIGH",
            "message": f"⚠️ High Air Pollution Alert! PM2.5 level at {pm_value}μg/m³",
            "recommendation": "Monitor closely - Possible traffic congestion or construction"
        })
    
    # Noise Alert Logic
    if noise_value > 90:
        alerts.append({
            "type": "CRITICAL_NOISE_POLLUTION",
            "level": "CRITICAL",
            "message": f"🚨 CRITICAL Noise Pollution Alert! Noise level at {noise_value}dB",
            "recommendation": "Immediate noise control measures required"
        })
    elif noise_value > 80:
        alerts.append({
            "type": "HIGH_NOISE_POLLUTION",
            "level": "HIGH",
            "message": f"⚠️ High Noise Pollution Alert! Noise level at {noise_value}dB",
            "recommendation": "Possible event/construction activity - Monitor area"
        })
    
    # Overall Status
    if not alerts:
        return {
            "status": "NORMAL",
            "message": "✅ Pollution levels within normal range",
            "alerts": [],
            "overall_level": "SAFE"
        }
    elif any(alert["level"] == "CRITICAL" for alert in alerts):
        return {
            "status": "CRITICAL",
            "message": "🚨 CRITICAL ALERT - Immediate attention required!",
            "alerts": alerts,
            "overall_level": "DANGER"
        }
    else:
        return {
            "status": "WARNING",
            "message": "⚠️ Warning - Pollution levels elevated",
            "alerts": alerts,
            "overall_level": "CAUTION"
        }

def get_pollution_category(pm_value):
    """
    Categorize PM2.5 levels according to WHO standards
    
    Args:
        pm_value (int): PM2.5 concentration
        
    Returns:
        str: Pollution category
    """
    if pm_value <= 12:
        return "Good"
    elif pm_value <= 35:
        return "Moderate"
    elif pm_value <= 55:
        return "Unhealthy for Sensitive Groups"
    elif pm_value <= 150:
        return "Unhealthy"
    elif pm_value <= 250:
        return "Very Unhealthy"
    else:
        return "Hazardous"

def get_noise_category(noise_value):
    """
    Categorize noise levels
    
    Args:
        noise_value (int): Noise level in dB
        
    Returns:
        str: Noise category
    """
    if noise_value <= 40:
        return "Quiet"
    elif noise_value <= 60:
        return "Moderate"
    elif noise_value <= 80:
        return "Loud"
    else:
        return "Very Loud"