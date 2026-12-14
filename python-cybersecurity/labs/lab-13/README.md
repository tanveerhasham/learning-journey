# Lab 13 — System Inventory

## Objective

Collect basic system information from the local computer using Python. This exercise practices using standard-library modules to identify the operating system, OS release, Python version and hostname.

## Tools

- Python 3.14.2
- PyCharm
- Python standard-library modules: `platform`, `socket` and `sys`

## Method

The script uses:
- `platform.system()` to identify the operating system.
- `platform.release()` to retrieve the OS release.
- `sys.version.split()[0]` to display the Python version.
- `socket.gethostname()` to retrieve the local hostname.

## Observed Results

The script ran successfully and returned:

```text
System Inventory Lab
--------------------
Operating System: Windows
OS Version: 11
Python Version: 3.14.2
Hostname: [REDACTED]
```

The hostname is intentionally redacted in this public report to avoid exposing a device identifier. The original value was checked locally during the exercise.

## Evidence

![Lab 13 — System Inventory](../screenshort/lab-13/Screenshot%202026-12-14%20104941.png)

## Source Code

[View lab13_system_inventory.py](../screenshort/lab-13/lab13_system_inventory.py)

## Security Relevance

System inventory is a basic defensive-security task. Analysts and administrators use operating-system and host information to understand which systems are present, support asset tracking, and provide context during troubleshooting and security investigations.

## Privacy Note

Hostnames and other device identifiers can reveal information about a computer or its owner. Sanitize them before publishing screenshots, logs or reports.

## Status

Completed and tested locally. Screenshot evidence and source code are included in this lab folder.
