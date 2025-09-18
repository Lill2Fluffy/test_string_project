import pytest
from app.utils.check_string import only_letters


def test_only_letters_latin():
    """Только латинские буквы."""
    assert only_letters("Hello") is True
    assert only_letters("WORLD") is True


def test_only_letters_cyrillic():
    """Только кириллические буквы."""
    assert only_letters("Привет") is True
    assert only_letters("Ёжик") is True


def test_only_letters_mixed():
    """Смешанные буквы: латиница + кириллица."""
    assert only_letters("HelloПривет") is True


def test_only_letters_with_digits():
    """Буквы + цифры = False."""
    assert only_letters("Test123") is False
    assert only_letters("Привет1") is False


def test_only_letters_with_symbols():
    """Буквы + спецсимволы = False."""
    assert only_letters("Hello!") is False
    assert only_letters("Привет?") is False
    assert only_letters("Hi-There") is False


def test_only_letters_with_spaces():
    """Буквы + пробелы = False."""
    assert only_letters("Hello World") is False
    assert only_letters("Привет мир") is False


def test_only_letters_empty_string():
    """Пустая строка = False."""
    assert only_letters("") is False


def test_only_letters_only_digits():
    """Только цифры = False."""
    assert only_letters("12345") is False


def test_only_letters_only_symbols():
    """Только спецсимволы = False."""
    assert only_letters("!!!@@@") is False


