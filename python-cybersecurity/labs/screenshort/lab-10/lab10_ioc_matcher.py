# Lab 10: IOC Matcher
# Compare synthetic indicators with synthetic security events.

def load_iocs(filename):
    with open(filename, "r") as file:
        return {
            line.strip().lower()
            for line in file
            if line.strip()
        }


def match_iocs(iocs, events_file):
    matched_events = 0

    with open(events_file, "r") as file:
        for line_number, event in enumerate(file, start=1):
            event_lower = event.lower()

            matches = [
                ioc for ioc in iocs
                if ioc in event_lower
            ]

            if matches:
                matched_events += 1
                print(f"[IOC MATCH] Event {line_number}")
                print("Matched indicators:", ", ".join(matches))
                print("Event:", event.strip())
                print()
            else:
                print(f"[NO MATCH] Event {line_number}")
                print()

    print("------------------------------")
    print("IOC Matching Summary")
    print("Total events:", 4)
    print("Matching events:", matched_events)
    print("Non-matching events:", 4 - matched_events)


known_iocs = load_iocs("known_iocs.txt")

print("Loaded IOCs:", len(known_iocs))
print("------------------------------")

match_iocs(known_iocs, "security_events.txt")
