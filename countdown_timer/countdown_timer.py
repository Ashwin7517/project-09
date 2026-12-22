"""Compute a human-readable countdown to a target instant."""
import argparse
from datetime import datetime, timezone


def parse_target(text):
    dt = datetime.fromisoformat(text.replace("Z", "+00:00"))
    return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)


def breakdown(seconds):
    seconds = max(0, int(seconds))
    days, rem = divmod(seconds, 86400)
    hours, rem = divmod(rem, 3600)
    minutes, secs = divmod(rem, 60)
    return {"days": days, "hours": hours, "minutes": minutes, "seconds": secs}


def countdown(target, now=None):
    now = now or datetime.now(timezone.utc)
    delta = (target - now).total_seconds()
    return breakdown(delta), delta >= 0


def format_parts(parts):
    return ", ".join(f"{v} {k}" for k, v in parts.items())


def main():
    p = argparse.ArgumentParser(description="Countdown to a date/time")
    p.add_argument("target", help="ISO datetime, e.g. 2027-01-01T00:00:00")
    a = p.parse_args()
    parts, future = countdown(parse_target(a.target))
    print(("Time left: " if future else "Time elapsed: ") + format_parts(parts))


if __name__ == "__main__":
    main()
