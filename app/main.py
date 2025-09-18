from utils.check_string import only_letters

def main():
    """
    Точка входа: демонстрация работы only_letters.
    """
    test_cases = [
        "Hello",
        "Привет",
        "Ёжик",
        "HelloПривет",
        "Test123",
        "Привет1",
        "Hello!",
        "Привет?",                          
        "Hi-There",
        "Hello World",
        "Привет мир",
        "",
        "12345",
        "!!!@@@"
    ]

    for case in test_cases:
        print(f"'{case}' -> {only_letters(case)}")


if __name__ == "__main__":
    main()


