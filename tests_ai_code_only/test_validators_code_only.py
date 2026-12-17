"""Docstring-гүй кодоос бичсэн тестүүд. Анхаар: бичсэн AI спецификацийг өмнө нь харсан тул бүрэн "сохор" туршилт биш."""
from validators import is_valid_email, password_strength


def test_with_at():
    assert is_valid_email("a@b.com") is True


def test_without_at():
    assert is_valid_email("ab.com") is False


def test_test_com():
    assert is_valid_email("a@test.com") is False


def test_weak():
    assert password_strength("abc") == "weak"


def test_medium():
    assert password_strength("abcdefgh") == "medium"


def test_strong():
    assert password_strength("abcd1234") == "strong"
