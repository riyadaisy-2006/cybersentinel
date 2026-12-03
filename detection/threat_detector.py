def detect_threat(event_type, count):

    if event_type == "failed_login" and count >= 10:
        return "HIGH", "Multiple failed login attempts detected"

    elif event_type == "failed_login" and count >= 5:
        return "MEDIUM", "Suspicious failed login activity"

    elif event_type == "port_scan" and count >= 20:
        return "HIGH", "Possible port scanning activity detected"

    elif event_type == "port_scan" and count >= 5:
        return "MEDIUM", "Suspicious port scanning activity"

    elif event_type == "normal":
        return "LOW", "Normal activity detected. No major threat found"

    return "LOW", "No major suspicious activity detected"