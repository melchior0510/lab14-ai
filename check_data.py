import csv
import sys

FIELDS = ["name", "email", "age", "country", "role"]


with open(sys.argv[1], encoding="utf-8", newline="") as f:
    reader = csv.DictReader(f)
    rows = list(reader)

print("Нийт мөр:", len(rows))

problems = []
emails = {}

for n, row in enumerate(rows, start=2):

    for field in FIELDS:
        value = (row.get(field) or "").strip()

        if value == "":
            problems.append(f"Мөр {n}: {field} хоосон")

    age = (row.get("age") or "").strip()

    if age:
        if not age.isdigit() or not (0 < int(age) < 120):
            problems.append(f"Мөр {n}: age буруу")

    email = (row.get("email") or "").strip()

    if email:
        if email.count("@") != 1 or "." not in email.split("@")[-1]:
            problems.append(f"Мөр {n}: email формат буруу")

        email = email.lower()

        if email not in emails:
            emails[email] = []

        emails[email].append(n)


for email, lines in emails.items():

    if len(lines) > 1:
        line_numbers = ", ".join(map(str, lines))

        problems.append(
            f"Мөр {line_numbers}: {email} давхардсан"
        )


if problems:
    for problem in problems:
        print(problem)
else:
    print("Асуудал олдсонгүй")

print("Асуудлын тоо:", len(problems))
