from flask import Flask, render_template, jsonify, request, redirect, url_for
from datetime import datetime
import ipaddress

from detection.threat_detector import detect_threat

app = Flask(__name__)

events = []


# Validate IP address
def validate_ip(source_ip):
    try:
        ipaddress.ip_address(source_ip)
        return True
    except ValueError:
        return False


# Dashboard
@app.route("/")
def home():
    stats = {
        "total": len(events),
        "high": sum(1 for e in events if e[4] == "HIGH"),
        "medium": sum(1 for e in events if e[4] == "MEDIUM")
    }

    return render_template(
        "index.html",
        stats=stats,
        events=events
    )


# Analyze Security Event
@app.route("/add_security_event", methods=["POST"])
def add_security_event():

    event_type = request.form.get("event_type", "normal")
    source_ip = request.form.get("source_ip", "").strip()

    try:
        count = int(request.form.get("count", 1))
    except (ValueError, TypeError):
        return "Invalid event count", 400

    if not 1 <= count <= 1000:
        return "Event count must be between 1 and 1000", 400

    if event_type not in ["failed_login", "port_scan", "normal"]:
        return "Invalid event type", 400

    if not validate_ip(source_ip):
        return "Invalid IP address", 400

    threat_level, message = detect_threat(event_type, count)

    event = (
        len(events) + 1,
        event_type,
        count,
        source_ip,
        threat_level,
        message,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    )

    events.append(event)

    return redirect(url_for("home"))


# Clear Security History
@app.route("/clear_history", methods=["POST"])
def clear_history():
    events.clear()
    return redirect(url_for("home"))


# API: System Status
@app.route("/api/status")
def status():
    return jsonify({
        "project": "CyberSentinel",
        "status": "Running",
        "timestamp": datetime.now().isoformat()
    })


# API: Security Events
@app.route("/api/events")
def get_events():
    return jsonify({
        "total": len(events),
        "events": events
    })


# API: Create Alert
@app.route("/api/alerts", methods=["POST"])
def create_alert():

    data = request.get_json(silent=True) or {}

    severity = str(data.get("severity", "LOW")).upper()

    if severity not in ["LOW", "MEDIUM", "HIGH", "CRITICAL"]:
        return jsonify({
            "error": "Invalid severity"
        }), 400

    alert = {
        "id": len(events) + 1,
        "message": str(data.get("message", "Test alert")),
        "severity": severity,
        "timestamp": datetime.now().isoformat()
    }

    return jsonify({
        "success": True,
        "alert": alert
    }), 201


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )