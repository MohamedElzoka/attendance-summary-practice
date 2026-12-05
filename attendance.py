"""Attendance summary: per-student attendance rates from a CSV export.

Input CSV columns: student_id,date,status
  - status is one of present / absent / late / excused (any letter case)
  - 'present' and 'late' count as attended

Duplicate rows for the same (student_id, date) are counted once.

Usage:
    python3 attendance.py attendance.csv [threshold]

    threshold is the warning cutoff in percent (default 75). Students
    strictly below it are flagged BELOW THRESHOLD; exactly at it is OK.
"""

import csv
import sys

ATTENDED_STATUSES = {"present", "late"}
KNOWN_STATUSES = ATTENDED_STATUSES | {"absent", "excused"}
DEFAULT_THRESHOLD = 75.0


def summarize(path):
    """Read the CSV at `path` and return per-student (attended, total) counts.

    Status matching is case-insensitive. Duplicate (student_id, date) rows
    are counted once. Unknown statuses raise ValueError so bad data is loud
    instead of silently miscounted.
    """
    counts = {}
    seen = set()
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            student = row["student_id"].strip()
            date = row["date"].strip()
            status = row["status"].strip().lower()
            if status not in KNOWN_STATUSES:
                raise ValueError(f"unknown status {row['status']!r} for {student} on {date}")
            key = (student, date)
            if key in seen:
                continue
            seen.add(key)
            attended, total = counts.get(student, (0, 0))
            counts[student] = (attended + (status in ATTENDED_STATUSES), total + 1)
    return counts


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    threshold = float(argv[2]) if len(argv) > 2 else DEFAULT_THRESHOLD
    counts = summarize(argv[1])
    if not counts:
        print("no attendance records found")
        return 0
    for student in sorted(counts):
        attended, total = counts[student]
        rate = 100.0 * attended / total
        flag = "OK" if rate >= threshold else "BELOW THRESHOLD"
        print(f"{student}: {attended}/{total} sessions ({rate:.1f}%) {flag}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
