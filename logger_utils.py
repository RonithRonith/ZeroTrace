import os
import json
import time

LOG_FILE = "activity_log.json"

def log_activity(action, file_path):
    log_entry = {
        "action": action,
        "file": file_path,
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
    }

    logs = []
    if os.path.exists(LOG_FILE):
        with open(LOG_FILE, 'r') as f:
            try:
                logs = json.load(f)
            except:
                logs = []

    logs.append(log_entry)
    with open(LOG_FILE, 'w') as f:
        json.dump(logs, f, indent=4)
