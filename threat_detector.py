def detect_threat(event_type, count):

    if event_type == "failed_login" and count >= 5:
        return "HIGH", "Multiple failed login attempts detected"

    elif event_type == "port_scan" and count >= 10:
        return "MEDIUM", "Possible port scanning activity detected"

    elif event_type == "normal":
        return "LOW", "Normal activity detected. No major threat found"

    else:
        return "LOW", "No major suspicious activity detected"
    from detection.threat_detector import detect_threat