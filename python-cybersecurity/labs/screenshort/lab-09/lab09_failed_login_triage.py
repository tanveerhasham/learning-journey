import csv
from collections import defaultdict
from datetime import datetime, timedelta

failed_events = []

with open("failed_logins.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        if row["status"].lower() == "failed":
            row["timestamp"] = datetime.strptime(
                row["timestamp"], "%Y-%m-%d %H:%M:%S"
            )
            failed_events.append(row)

print("FAILED LOGIN TRIAGE")
print("-------------------")

# Count failed attempts by username
user_counts = defaultdict(int)

for event in failed_events:
    user_counts[event["username"]] += 1

print("\nFailed attempts by account:")

for username, count in user_counts.items():
    print(username, ":", count)

# Check for 2 or more failures within 5 minutes
print("\n5-Minute Window Review:")

for username in user_counts:
    user_events = sorted(
        [event for event in failed_events
         if event["username"] == username],
        key=lambda event: event["timestamp"]
    )

    suspicious = False

    for i in range(len(user_events)):
        window_end = user_events[i]["timestamp"] + timedelta(minutes=5)

        attempts = [
            event for event in user_events
            if user_events[i]["timestamp"] <= event["timestamp"] <= window_end
        ]

        if len(attempts) >= 2:
            suspicious = True
            break

    if suspicious:
        print("REVIEW:", username, "- Multiple failures within 5 minutes")