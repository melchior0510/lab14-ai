"""Claude (Sonnet 5.5) спецификаци + кодыг бүтнээр нь харж бичсэн тестүүд. Спецификацийг үнэн гэж үзсэн."""
import pytest
from validators import is_valid_email, password_strength


@pytest.mark.parametrize("email", ["a@b.co", "bold@example.edu", "x.y@mail.example.mn"])
def test_valid_email(email):
    assert is_valid_email(email) is True


def test_email_without_at():
    assert is_valid_email("abc.com") is False


def test_email_two_at():
    assert is_valid_email("a@@b.com") is False


def test_email_domain_without_dot():
    assert is_valid_email("a@b") is False


def test_email_dot_only_before_at():
    assert is_valid_email("a.b@com") is False


def test_email_empty_local():
    assert is_valid_email("@b.com") is False


def test_email_test_com_rejected():
    assert is_valid_email("a@test.com") is False


def test_email_test_com_uppercase_rejected():
    assert is_valid_email("A@TEST.COM") is False


def test_email_similar_domain_allowed():
    assert is_valid_email("a@mytest.com") is True


def test_email_dot_at_domain_start():
    # Спецификаци тодорхойгүй: үгчилсэн уншилтаар '@'-ийн дараа '.' байгаа тул True гэж сонгов
    assert is_valid_email("a@.com") is True


@pytest.mark.parametrize("pw,expected", [
    ("", "weak"), ("abc1234", "weak"),
    ("abcdefgh", "medium"), ("12345678", "medium"), ("!!!!!!!!", "medium"),
    ("abcd1234", "strong"), ("нууцүг12", "strong"),
])
def test_password_strength(pw, expected):
    assert password_strength(pw) == expected
