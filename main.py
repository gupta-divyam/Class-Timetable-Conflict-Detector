import csv

from timetable import check, conflicts, days, free, load, save, show


def get_day():
    day = input("Day (e.g. Monday): ").strip().title()
    if day not in days:
        raise ValueError("Enter a full weekday name.")
    return day


def get_times():
    start = input("Start (HH:MM): ").strip()
    end = input("End (HH:MM): ").strip()
    return start, end


def entry():
    name = input("Class name: ").strip()
    day = get_day()
    start, end = get_times()
    check(name, day, start, end)
    return [name, day, start, end]


def week(rows):
    for day in days:
        show(rows, day)


def change(rows, choice):
    new = rows.copy()
    if choice == "1":
        new.append(entry())
    else:
        if not rows:
            print("No classes.")
            return rows
        week(rows)
        num = int(input("Class number: "))
        if not 1 <= num <= len(rows):
            raise ValueError("Invalid class number.")
        if choice == "2":
            new[num - 1] = entry()
        else:
            new.pop(num - 1)
    save(new)
    print("Schedule saved.")
    conflicts(new)
    return new


def main():
    try:
        rows = load()
    except (OSError, ValueError, csv.Error) as error:
        print("Cannot load schedule.csv:", error)
        return

    print("Class Timetable Conflict Detector")
    conflicts(rows)
    while True:
        print("\n1. Add   2. Edit   3. Remove   4. Day   5. Week   6. Free time   0. Exit")
        choice = input("Choice: ").strip()
        try:
            if choice == "0":
                break
            elif choice in ("1", "2", "3"):
                rows = change(rows, choice)
            elif choice == "4":
                show(rows, get_day())
            elif choice == "5":
                week(rows)
            elif choice == "6":
                day = get_day()
                start, end = get_times()
                slots = free(rows, day, start, end)
                if not slots:
                    print("No free time in this range.")
                for x, y in slots:
                    print(f"{x}-{y}")
            else:
                print("Choose a number from 0 to 6.")
        except (ValueError, OSError, csv.Error) as error:
            print("Error:", error)


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print()
