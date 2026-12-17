#!/usr/bin/env python3
"""
Лаб 14, Ажил 5: өгөгдлийн чанарын дүрэмд суурилсан шалгалт.

Ажиллуулах:  python3 check_staff.py staff.csv units.csv
Спецификаци: DATA_DICTIONARY.md

Функц бүр [(мөрийн_дугаар, шалтгаан), ...] жагсаалт буцаана.
Шалтгаан нь богино дүрмийн код байна (жишээ: "U1" эсвэл "U1 яг ижил мөр").
Нэг мөр нэг хэмжүүрт хэд хэдэн шалтгаантай байж болно. ДҮГНЭЛТ хэсэгт мөрийг
нэг л удаа тоолно.

Зөвхөн Python стандарт сан хэрэглэхэд хангалттай (csv, re, datetime, collections).
"""
import csv
import re
import sys
from collections import Counter
from datetime import date

AS_OF = date(2026, 9, 1)


def load(path):
    """CSV-г [(мөрийн_дугаар, dict), ...] болгоно. Толгой = 1-р мөр."""
    with open(path, encoding="utf-8", newline="") as f:
        return [(n, r) for n, r in enumerate(csv.DictReader(f), start=2)]


# ------------------------------------------------------------------ Uniqueness
def check_uniqueness(rows):
    """Жишээ болгож U1-ийг бичиж өгсөн. U2-ийг (staff_id зөрчил) ТА нэм."""
    found = []
    seen = set()
    for n, r in rows:
        key = tuple(r.values())
        if key in seen:
            found.append((n, "U1 яг ижил мөр"))
        seen.add(key)
    owner, copies = {}, {n for n, _ in found}
    for n, r in rows:
        person = (r["lastname"].strip(), r["firstname"].strip())
        first = owner.setdefault(r["staff_id"], person)
        if first != person and n not in copies:
            found.append((n, "U2 staff_id өөр хүнд олгогдсон"))
    return found


# ------------------------------------------------------------------ Completeness
def is_missing(value):
    """Хоосон, зай, '-', '0', 'мэдээлэл байхгүй' (латин v-тэй бичлэг орно)."""
    v = " ".join((value or "").split()).lower().replace("v", "ү")
    return v in {"", "-", "0", "мэдээлэл байхгүй"}


def check_completeness(rows):
    return [(n, f"C1 {k} утгагүй") for n, r in rows for k, v in r.items() if is_missing(v)]


# ------------------------------------------------------------------ Validity
EMAIL = re.compile(r"[A-Za-z0-9._+-]+@[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}")
FORMATS = (
    ("staff_id", r"S[0-9]{5}", "V1"),
    ("ext_phone", r"[0-9]{4}", "V4"),
    ("room", r"[0-9]{3}[а-яөү]?", "V5"),
)


def parse_date(value):
    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value):
        return None
    try:
        return date.fromisoformat(value)
    except ValueError:
        return None


def check_validity(rows):
    found = []
    for n, r in rows:
        for field, pattern, code in FORMATS:
            if not is_missing(r[field]) and not re.fullmatch(pattern, r[field]):
                found.append((n, f"{code} {field}={r[field]!r}"))
        if not is_missing(r["email"]) and not EMAIL.fullmatch(r["email"]):
            found.append((n, f"V2 email={r['email']!r}"))
        for field in ("hire_date", "updated_at"):
            if not is_missing(r[field]) and parse_date(r[field]) is None:
                found.append((n, f"V3 {field}={r[field]!r}"))
        hired = parse_date(r["hire_date"])
        if hired and hired > AS_OF:
            found.append((n, f"V6 hire_date={r['hire_date']} as-of-оос хойш"))
    return found


# ------------------------------------------------------------------ Consistency
NAME = re.compile(r"[А-ЯЁӨҮа-яёөү]+(-[А-ЯЁӨҮа-яёөү]+)*")
JOB_TITLES = {
    "Профессор", "Дэд профессор", "Ахлах багш", "Багш", "Туслах багш", "Мэргэжилтэн",
    "Ахлах мэргэжилтэн", "Нягтлан бодогч", "Номын санч", "Инженер", "Менежер",
}
EDUCATION = {"Бакалавр", "Магистр", "Доктор"}


def check_consistency(rows):
    found = []
    for n, r in rows:
        for field in ("lastname", "firstname"):
            value = r[field]
            if is_missing(value):
                continue
            words = value.split()
            if value != " ".join(words):
                found.append((n, f"N1 {field} илүү зай {value!r}"))
            if not all(NAME.fullmatch(w) for w in words):
                found.append((n, f"N2 {field} кирилл бус тэмдэгт {value!r}"))
            elif len(words) > 1:
                found.append((n, f"N1 {field} дотроо зайтай {value!r}"))
        for field, allowed, code in (("job_title", JOB_TITLES, "N3"), ("education", EDUCATION, "N4")):
            if not is_missing(r[field]) and r[field] not in allowed:
                found.append((n, f"{code} {field}={r[field]!r}"))
    return found


# ------------------------------------------------------------------ Accuracy
def check_accuracy(rows, units):
    found = []
    for n, r in rows:
        uid, name = r["unit_id"], r["unit_name"]
        if is_missing(uid):
            continue
        if uid not in units:
            found.append((n, f"A1 unit_id={uid!r} лавлахад алга"))
        elif not is_missing(name) and name != units[uid]:
            found.append((n, f"A2 unit_name={name!r} != {units[uid]!r}"))
    return found


# ------------------------------------------------------------------ Timeliness
STALE_BEFORE = date(2024, 9, 1)


def check_timeliness(rows):
    return [(n, f"T1 updated_at={r['updated_at']}") for n, r in rows
            if (d := parse_date(r["updated_at"])) and d < STALE_BEFORE]


# ------------------------------------------------------------------ De-identification
def k_anonymity(rows, qi=("unit_id", "job_title", "education")):
    """Хагас таниулагч (qi) хослол нь ГАНЦХАН мөрт таарч буй (k=1) мөрийн дугаарууд."""
    counts = Counter(tuple(r[k] for k in qi) for _, r in rows)
    return [n for n, r in rows if counts[tuple(r[k] for k in qi)] == 1]


# ======================================================== өөрчлөх шаардлагагүй
DIMENSIONS = [
    ("Uniqueness", check_uniqueness), ("Completeness", check_completeness),
    ("Validity", check_validity), ("Consistency", check_consistency),
    ("Accuracy", check_accuracy), ("Timeliness", check_timeliness),
]


def run(staff_path, units_path):
    rows = load(staff_path)
    units = {r["unit_id"]: r["unit_name"] for _, r in load(units_path)}
    total, summary = len(rows), {}
    for dim, fn in DIMENSIONS:
        found = fn(rows, units) if dim == "Accuracy" else fn(rows)
        print(f"\n== {dim} ==")
        for n, why in found:
            print(f"  Мөр {n}: {why}")
        summary[dim] = len({n for n, _ in found})
    print(f"\nДҮГНЭЛТ (нийт {total} мөр)")
    print(f"{'Хэмжүүр':<14}{'Зөрчилтэй мөр':>15}{'Оноо':>9}")
    for dim, _ in DIMENSIONS:
        b = summary[dim]
        print(f"{dim:<14}{b:>15}{100 * (total - b) / total:>8.1f}%")
    print(f"\nk-anonymity (unit_id, job_title, education): ганц таарах (k=1) мөр — {len(k_anonymity(rows))}")
    return summary


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Хэрэглээ: python3 check_staff.py staff.csv units.csv")
    run(sys.argv[1], sys.argv[2])
