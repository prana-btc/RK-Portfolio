import json
import os

STATS_FILE = 'stats.json'

if os.path.exists(STATS_FILE):
    with open(STATS_FILE, 'r') as f:
        stats = json.load(f)
    print(f"Level: {stats['level']}")
    print(f"Date: {stats['last_run']}")
    print(f"Health: {stats['health']}/100")
    print(f"Stamina (days in a row): {stats['stamina']}/∞")
    print(f"Mana (first try success): {stats['mana']}/∞")
else:
    print("Stats file not found.")

print('Testing VS Code')

