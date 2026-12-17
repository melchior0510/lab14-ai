"""
Дүрэм бол КОД — тиймээс дүрмийг ч тестлэнэ (Лекц 8).
Хэмжүүр бүрд дор хаяж: нэг "зөрчил олох ёстой" тест, нэг "цэвэр мөрийг
зөрчил гэж тоолохгүй" тест бич (false positive-оос сэргийлнэ).

Ажиллуулах:  pytest -v
"""
import pytest

from check_staff import (check_accuracy, check_completeness, check_consistency,
                         check_timeliness, check_uniqueness, check_validity, k_anonymity)


def row(**kw):
    """Толины бүх дүрмийг хангасан ЦЭВЭР мөр. Шаардлагатай талбараа kw-ээр дар."""
    base = {
        "staff_id": "S10001", "lastname": "Бат", "firstname": "Болд",
        "unit_id": "U01", "unit_name": "Компьютерийн ухааны тэнхим",
        "job_title": "Багш", "education": "Магистр",
        "email": "bold.b@example.edu", "ext_phone": "1234", "room": "304",
        "hire_date": "2015-09-01", "updated_at": "2026-03-01",
    }
    base.update(kw)
    return base


def rows_of(*dicts):
    return [(n, d) for n, d in enumerate(dicts, start=2)]


def test_u1_exact_duplicate_is_found():
    rows = rows_of(row(), row())
    assert [n for n, _ in check_uniqueness(rows)] == [3]


def test_u1_clean_rows_have_no_duplicates():
    rows = rows_of(row(), row(staff_id="S10002", firstname="Сүх", email="sukh.b@example.edu"))
    assert check_uniqueness(rows) == []

UNITS = {"U01": "Компьютерийн ухааны тэнхим"}


def test_u2_same_id_other_person():
    rows = rows_of(row(), row(firstname="Сүх"))
    assert [n for n, _ in check_uniqueness(rows)] == [3]


@pytest.mark.parametrize("value", ["", " ", "-", "0", "мэдээлэл байхгvй"])
def test_completeness_placeholder_found(value):
    assert len(check_completeness(rows_of(row(room=value)))) == 1


def test_completeness_clean():
    assert check_completeness(rows_of(row())) == []


@pytest.mark.parametrize("field,value", [
    ("email", "a@@example.edu"), ("email", "a@example.edu; b@example.edu"),
    ("hire_date", "2026-13-01"), ("hire_date", "2026-09-02"), ("room", "30"), ("ext_phone", "12a4"),
])
def test_validity_found(field, value):
    assert len(check_validity(rows_of(row(**{field: value})))) == 1


def test_validity_clean_and_boundaries():
    assert check_validity(rows_of(row(hire_date="2026-09-01", room="321а"))) == []


@pytest.mark.parametrize("field,value", [
    ("firstname", "T\u044dмүүлэн"), ("lastname", " Сүх"), ("education", "MSc"),
])
def test_consistency_found(field, value):
    assert len(check_consistency(rows_of(row(**{field: value})))) == 1


def test_consistency_clean_hyphen():
    assert check_consistency(rows_of(row(lastname="Бат-Эрдэнэ"))) == []


def test_accuracy_mismatch_found():
    assert len(check_accuracy(rows_of(row(unit_name="Номын сан")), UNITS)) == 1


def test_accuracy_clean():
    assert check_accuracy(rows_of(row()), UNITS) == []


def test_timeliness_stale_found():
    assert len(check_timeliness(rows_of(row(updated_at="2024-08-31")))) == 1


def test_timeliness_boundary_is_fresh():
    assert check_timeliness(rows_of(row(updated_at="2024-09-01"))) == []


def test_k_anonymity():
    rows = rows_of(row(), row(), row(job_title="Инженер"))
    assert k_anonymity(rows) == [4]
