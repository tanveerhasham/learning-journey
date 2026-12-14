# Lab 09 — Failed-Login Triage

## Objective

Analyze synthetic authentication events to summarize failed login attempts by account and flag accounts with at least two failures inside a five-minute window for further review.

## Tools and files

- Python 3
- PyCharm
- Python standard-library modules: `csv`, `collections`, and `datetime`
- [Python triage script](../screenshort/lab-09/lab09_failed_login_triage.py)
- [Synthetic CSV input](../screenshort/lab-09/failed_logins.csv)

## Practical work

The script reads the CSV file with `csv.DictReader`, selects rows whose status is `failed`, and parses their timestamps. It then:

1. Counts failed attempts for each username.
2. Sorts each account's failed events by timestamp.
3. Checks whether any five-minute window contains two or more failed events.
4. Prints a `REVIEW` message for accounts meeting that threshold.

## Observed results

The uploaded execution screenshot and sample CSV support these results:

- **ali:** 3 failed attempts; review threshold met (09:00 and 09:04 are within five minutes).
- **ahmad:** 3 failed attempts; review threshold met (09:02 and 09:06 are within five minutes).
- **sara:** 1 failed attempt; review threshold not met.

The review logic uses a five-minute window starting at each failed event and includes events at the five-minute boundary.

## SOC interpretation

A burst of failed logins can be a useful triage signal for an analyst. It may warrant checking source IP, successful logins around the same period, account context, and other endpoint or identity events. A threshold match is not proof of brute force or account compromise; legitimate user mistakes and automated services can also produce failures.

All records and IP addresses in this exercise are synthetic documentation data.

## Evidence

![Lab 09 Failed-Login Triage execution output](../screenshort/lab-09/Screenshot%202026-12-14%20100850.png)

## Skills practiced

- Reading CSV authentication events with `csv.DictReader`
- Filtering failed login records
- Counting events by account
- Parsing and sorting timestamps
- Applying a time-window threshold
- Producing review candidates without overstating an alert
