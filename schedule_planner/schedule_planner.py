"""Find free time slots between busy intervals."""
import argparse


def to_minutes(hhmm):
    h, m = map(int, hhmm.split(":"))
    return h * 60 + m


def to_hhmm(minutes):
    return f"{minutes // 60:02d}:{minutes % 60:02d}"


def parse_busy(text):
    out = []
    for item in text.split(","):
        if not item.strip():
            continue
        a, b = item.strip().split("-")
        out.append((to_minutes(a), to_minutes(b)))
    return out


def free_slots(busy, start="09:00", end="17:00", duration=30):
    cursor = to_minutes(start)
    limit = to_minutes(end)
    slots = []
    for b_start, b_end in sorted(busy):
        gap = min(b_start, limit) - cursor
        if gap >= duration:
            slots.append((to_hhmm(cursor), to_hhmm(cursor + duration)))
        cursor = max(cursor, b_end)
    if limit - cursor >= duration:
        slots.append((to_hhmm(cursor), to_hhmm(cursor + duration)))
    return slots


def main():
    p = argparse.ArgumentParser(description="Find free meeting slots")
    p.add_argument("--busy", default="", help='e.g. "09:30-10:00,13:00-14:00"')
    p.add_argument("--start", default="09:00")
    p.add_argument("--end", default="17:00")
    p.add_argument("--duration", type=int, default=30, help="minimum slot length in minutes")
    a = p.parse_args()
    slots = free_slots(parse_busy(a.busy), a.start, a.end, a.duration)
    print("\n".join(f"{s}-{e}" for s, e in slots) if slots else "No free slots found")


if __name__ == "__main__":
    main()
