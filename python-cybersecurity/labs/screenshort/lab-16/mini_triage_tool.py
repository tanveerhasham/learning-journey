security_events = [
    {"username": "ali", "status": "failed"},
    {"username": "sara", "status": "success"},
    {"username": "ali", "status": "failed"},
    {"username": "ahmad", "status": "failed"},
    {"username": "ali", "status": "failed"},
    {"username": "sara", "status": "failed"},
    {"username": "ali", "status": "failed"},
]

threshold = 3
failed_counts = {}

for event in security_events:
    if event["status"] == "failed":
        username = event["username"]
        failed_counts[username] = failed_counts.get(username, 0) + 1

print("Mini Security Triage Tool")
print("-------------------------")
print(f"Total events: {len(security_events)}")
print(f"Failed login events: {sum(failed_counts.values())}")
print("\nFailed logins by user:")

for username, count in failed_counts.items():
    print(f"{username}: {count}")

print("\nTriage Alerts:")
alerts_found = False

for username, count in failed_counts.items():
    if count >= threshold:
        print(f"ALERT: {username} has {count} failed logins")
        alerts_found = True

if not alerts_found:
    print("No accounts reached the alert threshold.")