"""Unit tests for layout conversion (convert text by key position)."""

import pytest

from src.converter import convert


def test_en_to_ru_hello():
    """ghbdtn -> привет (welcome/hello)."""
    assert convert("ghbdtn", "en", "ru") == "привет"


def test_en_to_ru_phrase():
    """Example phrase: ghbdtn rfr ltkf -> привет как дела."""
    assert convert("ghbdtn rfr ltkf", "en", "ru") == "привет как дела"


def test_ru_to_en_hello():
    """руддщ -> hello (typed in Russian layout, meant English)."""
    assert convert("руддщ", "ru", "en") == "hello"


def test_ru_to_en_phrase():
    """руддщ рщц фку нщг -> hello how are you."""
    assert convert("руддщ рщц фку нщг", "ru", "en") == "hello how are you"


def test_roundtrip_en_ru():
    """Convert en->ru then ru->en returns original (for mapped chars)."""
    original = "hello"
    to_ru = convert(original, "en", "ru")
    back = convert(to_ru, "ru", "en")
    assert back == original


def test_roundtrip_ru_en():
    """Convert ru->en then en->ru returns original (for mapped chars)."""
    original = "привет"
    to_en = convert(original, "ru", "en")
    back = convert(to_en, "en", "ru")
    assert back == original


def test_unmapped_characters_unchanged():
    """Digits and unknown chars are left as-is."""
    result = convert("ghbdtn 123", "en", "ru")
    assert result == "привет 123"


def test_en_to_he():
    """English to Hebrew by key position (smoke test)."""
    result = convert("qwerty", "en", "he")
    # q->/, w->', e->ק, r->ר, t->א, y->ט
    assert result == "/'קראט"


def test_ru_to_he():
    """Russian to Hebrew by key position (smoke test)."""
    result = convert("йцукен", "ru", "he")
    # same key positions as qwerty -> Hebrew
    assert result == "/'קראט"


def test_he_to_en():
    """Hebrew to English (reverse of en->he)."""
    # /'קראט is Hebrew for same keys as qwerty
    result = convert("/'קראט", "he", "en")
    assert result == "qwerty"


def test_invalid_layout_returns_unchanged():
    """Unknown layout id returns text unchanged."""
    assert convert("hello", "xx", "ru") == "hello"
    assert convert("hello", "en", "xx") == "hello"
