"""Date arithmetic and weekday reporting."""
import argparse
from datetime import date, timedelta

ISO = "%Y-%m-%d"


def parse_date(text):
    return date.fromisoformat(text)


def add_days(iso_date, days):
    return (parse_date(iso_date) + timedelta(days=days)).isoformat()


def days_between(start, end):
    return (parse_date(end) - parse_date(start)).days


def main():
    p = argparse.ArgumentParser(description="Date arithmetic")
    p.add_argument("date", help="YYYY-MM-DD")
    p.add_argument("--add", type=int, default=0, help="days to add (negative to subtract)")
    p.add_argument("--to", help="second YYYY-MM-DD date for difference")
    p.add_argument("--weekday", action="store_true")
    a = p.parse_args()
    d = parse_date(a.date)
    if a.add:
        d = d + timedelta(days=a.add)
        print(f"shifted: {d.isoformat()}")
    if a.weekday:
        print(f"weekday: {d.strftime('%A')}")
    if a.to:
        print(f"days between: {days_between(a.date, a.to)}")


if __name__ == "__main__":
    main()
