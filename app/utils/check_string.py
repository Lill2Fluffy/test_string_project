import re

def only_letters(input_text: str) -> bool:
    """
    Проверяет, состоит ли строка только из букв (латиница и кириллица, в любом регистре).

    Args:
        input_text (str): строка для проверки.

    Returns:
        bool: True, если строка содержит только буквы; False иначе.
    """
    if not input_text:
        return False

    return bool(re.fullmatch(r"[a-zA-Zа-яА-ЯёЁ]+", input_text))


