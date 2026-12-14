import json
from collections import defaultdict

filename = "security_events.json"

try:
    with open(filename, "r") as file:
        events = json.load(file)

    total_events = len(events)
    successful_logins = 0
    failed_logins = 0
    failed_by_user = defaultdict(int)

    for event in events:
        if event["event"] == "LOGIN_SUCCESS":
            successful_logins += 1

        elif event["event"] == "LOGIN_FAILED":
            failed_logins += 1
            failed_by_user[event["username"]] += 1

    print("JSON Security Log Analyzer")
    print("--------------------------")
    print("Total Events:", total_events)
    print("Successful Logins:", successful_logins)
    print("Failed Logins:", failed_logins)

    print("\nFailed Login Attempts by User:")

    for username, count in failed_by_user.items():
        print(username, ":", count)

    print("\nSecurity Alerts:")

    for username, count in failed_by_user.items():
        if count >= 2:
            print("WARNING:", username, "has multiple failed login attempts!")

except FileNotFoundError:
    print("Error: JSON file not found.")

except json.JSONDecodeError:
    print("Error: Invalid JSON format.")