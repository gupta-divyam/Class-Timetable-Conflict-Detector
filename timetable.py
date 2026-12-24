import csv
from pathlib import Path
from tempfile import TemporaryDirectory

file = Path(__file__).with_name("schedule.csv")
days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
fields = ["Name", "Day", "Start", "End"]


def check(name, day, start, end):
    if not name.strip() or day not in days:
        raise ValueError("Enter a class name and a valid weekday.")
    if len(name) > csv.field_size_limit():
        raise ValueError("Class name is too long.")
    check_times(start, end)


def check_times(start, end):
    for t in (start, end):
        if len(t) != 5 or t[2] != ":" or not (t[:2] + t[3:]).isdecimal():
            raise ValueError("Use HH:MM, for example 09:30.")
        if not t.isascii() or int(t[:2]) > 23 or int(t[3:]) > 59:
            raise ValueError("Use a time from 00:00 to 23:59.")
    if start >= end:
        raise ValueError("End time must be after start time.")


def load():
    rows = []
    try:
        with file.open(encoding="utf-8-sig", newline="") as f:
            reader = csv.reader(f, strict=True)
            if next(reader, None) != fields:
                raise ValueError("Expected CSV header Name,Day,Start,End.")
            for row in reader:
                if not row:
                    continue
                if len(row) != 4:
                    raise ValueError(f"Expected four fields on line {reader.line_num}.")
                check(*row)
                rows.append(row)
    except FileNotFoundError:
        return []
    return rows


def save(rows):
    with TemporaryDirectory(dir=file.parent) as folder:
        temp = Path(folder) / file.name
        with temp.open("w", encoding="utf-8", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(fields)
            writer.writerows(rows)
        temp.replace(file)


def daily(rows, day):
    times = []
    for i, row in enumerate(rows, 1):
        name, d, start, end = row
        if d == day:
            times.append((start, end, name, i))
    return sorted(times)


def show(rows, day):
    print(f"\n{day}")
    times = daily(rows, day)
    if not times:
        print("No classes.")
    for start, end, name, i in times:
        print(f"{i}. {start}-{end}  {name}")


def conflicts(rows):
    for day in days:
        times = daily(rows, day)
        for i, (_, end, name, num) in enumerate(times):
            for j in range(i + 1, len(times)):
                x, y, other, n = times[j]
                if x >= end:
                    break
                print(f"Conflict on {day} {x}-{min(end, y)}: "
                      f"{name} (#{num}) and {other} (#{n})")


def free(rows, day, start, end):
    if day not in days:
        raise ValueError("Enter a full weekday name.")
    check_times(start, end)
    slots = []
    for x, y, _, _ in daily(rows, day):
        if x >= end:
            break
        if start < x:
            slots.append((start, x))
        start = max(start, y)
    if start < end:
        slots.append((start, end))
    return slots
