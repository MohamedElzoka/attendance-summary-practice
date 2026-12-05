# Attendance Summary (AI-assisted practice task)

A small Python module for a teaching assistant's grading admin: it reads a CSV
export of class attendance and prints a per-student summary with attendance
rates and a below-threshold warning flag.

Built as an exercise in AI-assisted coding: an AI coding assistant generated
the module from a short specification, and the generated code was then tested
and critiqued. The specification, the critique of the generated code, and the
prompts used are in `SPEC_AND_CRITIQUE.md` and `PROMPTS.md`.

## Files

- `attendance.py` - the module (standard library only, Python 3.8+)
- `sample_attendance.csv` - synthetic sample data (fake student IDs, no real data)
- `empty.csv` - header-only file for the empty-input edge case
- `SPEC_AND_CRITIQUE.md` - the specification and the written critique
- `PROMPTS.md` - the prompts used during generation

## How to run

```
python3 attendance.py sample_attendance.csv
```

Expected output:

```
S01: 2/3 sessions (66.7%) BELOW THRESHOLD
S02: 1/3 sessions (33.3%) BELOW THRESHOLD
S03: 3/4 sessions (75.0%) OK
```

Optional second argument sets the warning threshold in percent (default 75):

```
python3 attendance.py sample_attendance.csv 60
```

Empty input exits cleanly:

```
python3 attendance.py empty.csv
# no attendance records found
```

## Notes

- All sample data is synthetic. No real student names, no API keys, no secrets.
- See `SPEC_AND_CRITIQUE.md` for what the generated code got right and wrong
  (including a case-sensitivity bug and a duplicate-row bug found by testing).
