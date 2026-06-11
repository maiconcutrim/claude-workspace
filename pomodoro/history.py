import json
import os
import datetime

from .config import HISTORY_FILE


def load_history():
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE) as f:
            return json.load(f)
    return {"sessions": [], "total_work_minutes": 0}


def save_history(history):
    with open(HISTORY_FILE, "w") as f:
        json.dump(history, f, indent=2)


def add_session(history, session_type, minutes):
    history["sessions"].append({
        "type": session_type,
        "minutes": minutes,
        "date": datetime.datetime.now().isoformat()
    })
    if session_type == "work":
        history["total_work_minutes"] += minutes
    save_history(history)


def today_sessions(history):
    today = datetime.date.today().isoformat()
    return [s for s in history["sessions"] if s["date"].startswith(today)]
