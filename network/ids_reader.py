import json

def read_suricata_alerts(file_path="eve.json"):
    alerts = 0
    try:
        with open(file_path, "r") as f:
            for line in f:
                event = json.loads(line)
                if event.get("event_type") == "alert":
                    alerts += 1
    except FileNotFoundError:
        pass

    return alerts
