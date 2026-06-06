import csv
from datetime import datetime
from config import LOG_FILE

def log_event(name, status):
    with open(LOG_FILE, "a") as f:
        writer = csv.writer(f)
        now = datetime.now()
        writer.writerow([
            now.strftime("%Y-%m-%d"),
            now.strftime("%H:%M:%S"),
            name,
            status
        ])
    print(f"📋 Logged: {name} — {status}")