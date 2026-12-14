# Lab 10 — IOC Matcher

## Objective
Build a simple Python tool that compares a list of known indicators of compromise (IOCs) with synthetic security events. The exercise demonstrates basic IOC matching and why a match should be treated as an investigation lead rather than proof of malicious activity.

## Lab files
- [Python IOC matcher](../screenshort/lab-10/lab10_ioc_matcher.py)
- [Synthetic IOC list](../screenshort/lab-10/known_iocs.txt)
- [Synthetic security events](../screenshort/lab-10/security_events.txt)

## Method
1. Loaded the indicators from `known_iocs.txt` into a Python set.
2. Read each event from `security_events.txt`.
3. Compared each event line against the loaded indicators, without case sensitivity.
4. Printed matching indicators and a summary of matching and non-matching events.

## Results
The practical run loaded three synthetic indicators and checked four synthetic event records:
- Event 1 matched `198.51.100.25`.
- Event 2 matched `suspicious-example.test`.
- Event 3 had no IOC match.
- Event 4 matched `bad-login.example.test`.

**Summary:** 4 events checked, 3 matching events, and 1 non-matching event.

## Evidence
The screenshot below shows the IOC matching output and summary from the practical run.

![Lab 10 — IOC Matcher execution evidence](../screenshort/lab-10/Screenshot%202026-12-14%20102014.png)

## False-positive consideration
An IOC match is an alert for further review, not confirmation of an attack. An indicator may appear in authorized testing, benign traffic, copied text, or outdated threat-intelligence data. A SOC analyst should validate the event context, source, timestamp, affected account or host, and other related telemetry before escalating.

## Security and data note
All indicators and events in this exercise are synthetic. The IP addresses use documentation ranges and the domains use the reserved `.test` namespace; they are not presented as real threat indicators.

## Skills practiced
- Reading indicator data from a text file.
- Using Python sets and list comprehensions.
- Searching event text and reporting matches.
- Distinguishing an IOC match from a confirmed security incident.
