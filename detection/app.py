from threat_detector import detect_threat


def main():
    print("CyberSentinel - Threat Detection Test")
    print("-" * 40)

    test_events = [
        ("failed_login", 12),
        ("port_scan", 25),
        ("normal", 3)
    ]

    for event_type, count in test_events:
        level, message = detect_threat(event_type, count)

        print(f"\nEvent Type : {event_type}")
        print(f"Event Count: {count}")
        print(f"Threat     : {level}")
        print(f"Message    : {message}")


if __name__ == "__main__":
    main()git show :3:README.md