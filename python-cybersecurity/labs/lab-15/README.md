# Lab 15 — Unit Testing

## Objective
Practice automated testing in Python with the built-in `unittest` framework. The lab tests small defensive security helper functions and checks both valid and invalid inputs.

## Tools
- Python 3.14.2
- PyCharm
- Python standard-library `unittest`

## Functions Tested
- `is_valid_port(port)`: returns whether a port is an integer within the valid TCP/UDP port range (1–65535).
- `is_suspicious_login(failed_attempts, threshold=5)`: returns whether the failed-login count has reached the configured threshold.

## Test Cases
1. Port 443 is accepted.
2. Port 0 is rejected.
3. Port 65536 is rejected.
4. Five failed login attempts are flagged at the default threshold.
5. Three failed login attempts are not flagged at the default threshold.

## Result
The five unit tests were run from PyCharm. The recorded practical run completed successfully with all five tests passing (`OK`).

## Evidence

![Lab 15 — Unit Testing](../screenshort/lab-15/Screenshot%202026-12-14%20111042.png)

## Source Code
- [security_tools.py](../screenshort/lab-15/security_tools.py)
- [test_security_tools.py](../screenshort/lab-15/test_security_tools.py)

## Learning Outcome
This exercise demonstrates how unit tests can check small functions automatically, catch invalid input handling issues, and provide repeatable checks when code changes.
