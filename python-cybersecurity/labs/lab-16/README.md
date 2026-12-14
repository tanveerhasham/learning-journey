# Lab 16 — Mini Triage Tool

## Objective
Build a small defensive Python triage tool that reviews synthetic authentication events, counts failed login attempts for each account, and flags accounts that reach a configurable threshold.

## Lab setup
- Language: Python 3
- Input: Seven synthetic authentication events
- Alert threshold: 3 failed logins per account
- Data handling: Synthetic test data only; no real account or production log data is used.

## How it works
1. Store sample authentication events as dictionaries in a list.
2. Ignore successful logins when calculating failed attempts.
3. Count failed attempts separately for each username.
4. Compare each account's count with the threshold.
5. Print a triage alert when an account reaches or exceeds the threshold.

## Result
The tool processed 7 events and identified 6 failed login events:
- `ali`: 4 failed attempts — alert generated because the count reached the threshold of 3.
- `ahmad`: 1 failed attempt — below the threshold.
- `sara`: 1 failed attempt — below the threshold.

**Observed alert:** `ALERT: ali has 4 failed logins`

This alert is a triage signal for analyst review, not proof of a compromise. Real investigations should also consider time windows, source IPs, account context and other relevant telemetry.

## Evidence
The screenshot below shows the practical code and its run output.

![Lab 16 — Mini Triage Tool screenshot](../screenshort/lab-16/Screenshot%202026-12-14%20111608.png)

## Source code
[View mini_triage_tool.py](../screenshort/lab-16/mini_triage_tool.py)

## Skills practiced
- Python lists and dictionaries
- Loops and conditional statements
- Counting and aggregating event data
- Threshold-based alert logic
- Basic security event triage

## Safety note
This exercise uses synthetic events for defensive learning. It does not access accounts, collect real credentials or perform network activity.
