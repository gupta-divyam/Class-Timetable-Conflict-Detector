# Class Timetable Conflict Detector

A Python command-line tool for managing weekly class schedules, finding overlapping classes and checking available time slots.

## Features

- Add, edit and remove classes.
- View daily and weekly timetables.
- Detect overlapping classes on the same day.
- Find free time within a selected time range.
- Save schedules locally in a CSV file.

## Run

```bash
python3 main.py
```

Uses the Python standard library. No external packages are required.

Enter full weekday names and times in 24-hour HH:MM format. Classes must start and end on the same day.

## Files

- `main.py` — command-line menu and user input.
- `timetable.py` — validation, conflict detection, free-time calculation and CSV storage.
- `schedule.csv` — generated locally when the schedule is saved.

Keep your personal schedule private when sharing the project.
