# Lab 11 — JSON Security Log Analyzer

## Objective

Use Python's built-in `json` module to read structured security events, summarize login activity, and identify accounts with repeated failed logins for further review.

## Lab files

- [Python analyzer](../screenshort/lab-11/lab11_json_security_log_analyzer.py)
- [Synthetic JSON events](../screenshort/lab-11/security_events.json)

## Method

1. Loaded the JSON array from `security_events.json` using `json.load()`.
2. Counted the total number of events.
3. Separated successful and failed login events.
4. Used `defaultdict(int)` to count failed logins by username.
5. Displayed a warning when an account had two or more failed login attempts.
6. Added exception handling for a missing JSON file and invalid JSON syntax.

## Results

The uploaded sample contains five synthetic events:

- Total events: **5**
- Successful logins: **2**
- Failed logins: **3**
- Ali: **1** failed login
- Ahmad: **2** failed logins

The analyzer displayed a warning for **ahmad** because the account had two failed login attempts.

## Execution evidence

![Lab 11 — JSON Security Log Analyzer execution](../screenshort/lab-11/Screenshot%202026-12-14%20102930.png)

## Security observation

Repeated failed logins can be a useful signal for SOC triage. This simple threshold is only an alert for investigation; it does not prove that an account was compromised. An analyst should validate timestamps, source IPs, surrounding activity, and the user's normal behavior before deciding whether the activity is malicious.

## Skills practiced

- Reading structured JSON data with Python
- Using `json.load()`
- Iterating through security event records
- Counting events with dictionaries and `defaultdict`
- Basic exception handling
- Identifying accounts for further security review

> **Data note:** The records and IP addresses in this exercise are synthetic and intended for learning only.
