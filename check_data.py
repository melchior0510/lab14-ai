#!/usr/bin/env python3
"""users CSV-ийн чанарын шалгалт. Толгой мөр = 1."""
import csv
import re
import sys

FIELDS = ["name", "email", "age", "country", "role"]
EMAIL = re.compile(r"[^@\s]+@[^@\s.]+(\.[^@\s.]+)+")


def check(path):
    with open(path, encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    problems, emails = [], {}
    for n, row in enumerate(rows, start=2):
        for field in FIELDS:
            if not (row.get(field) or "").strip():
                problems.append(f"Мөр {n}: {field} хоосон")
        email = (row.get("email") or "").strip()
        if email:
            emails.setdefault(email.lower(), []).append(n)
            if not EMAIL.fullmatch(email):
                problems.append(f"Мөр {n}: email={email} — формат буруу")
        age = (row.get("age") or "").strip()
        if age and not (age.isdecimal() and 0 < int(age) < 120):
            problems.append(f"Мөр {n}: age={age} — мужаас гадуур эсвэл тоо биш")
    for email, lines in emails.items():
        if len(lines) > 1:
            problems.append(f"Мөр {', '.join(map(str, lines))}: {email} давхардсан")
    return len(rows), problems


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Хэрэглээ: python3 check_data.py users.csv")
    total, problems = check(sys.argv[1])
    print(f"Нийт мөр: {total}")
    print("\n".join(problems) if problems else "Асуудал олдсонгүй")
    print(f"Асуудлын тоо: {len(problems)}")
