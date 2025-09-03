import json
import os
from datetime import datetime, timedelta

STATS_FILE = 'stats.json'
today = datetime.now().date().isoformat()
HEALTH_MAX = 100
HEALTH_LOSS_PER_ERROR = 10

# Initialize stats if file doesn't exist
if not os.path.exists(STATS_FILE):
    stats = {
        "level": 1,
        "health": HEALTH_MAX,
        "stamina": 1,
        "mana": 0,
        "last_run": today,
        "last_error": False
    }
else:
    with open(STATS_FILE, 'r') as f:
        stats = json.load(f)
    # Level up
    stats["level"] += 1
    # Stamina: check if last run was yesterday
    last_run_date = datetime.fromisoformat(stats["last_run"]).date()
    if (datetime.now().date() - last_run_date) == timedelta(days=1):
        stats["stamina"] += 1
    elif today != stats["last_run"]:
        stats["stamina"] = 1
    stats["last_run"] = today

error_occurred = False

try:
    # --- Place your main code here ---
    print('Testing VS Code')
    # --- End main code ---
except Exception as e:
    error_occurred = True
    print(f"Error: {e}")

if error_occurred:
    stats["health"] = max(0, stats["health"] - HEALTH_LOSS_PER_ERROR)
    stats["last_error"] = True
else:
    if not stats.get("last_error", False):
        stats["mana"] += 1
    stats["last_error"] = False

with open(STATS_FILE, 'w') as f:
    json.dump(stats, f)

print(f"Level: {stats['level']}")
print(f"Date: {today}")
print(f"Health: {stats['health']}/{HEALTH_MAX}")
print(f"Stamina (days in a row): {stats['stamina']}/∞")
print(f"Mana (first try success): {stats['mana']}/∞")