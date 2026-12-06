"""Проверка и поиск времени в формате ЧЧ:ММ:СС."""

import re


# Проверки по краям исключают части длинных записей вроде 12:34:56:78
TIME_PATTERN = re.compile(
    r"(?<![0-9]:)\b"
    r"(?:[01][0-9]|2[0-3]):[0-5][0-9]:[0-5][0-9]"
    r"\b(?!:[0-9])"
)


def is_valid_time(text: str) -> bool:
    """Проверяет, что вся строка содержит одно корректное время"""
    return TIME_PATTERN.fullmatch(text) is not None


def find_times(text: str) -> list[str]:
    """Возвращает найденные значения времени в порядке появления"""
    return TIME_PATTERN.findall(text)


def main() -> None:
    """Предлагает проверить время или найти все значения в файле"""
    print("1. Проверить введённое время")
    print("2. Найти время в текстовом файле")
    choice = input("Выберите режим (1 или 2): ").strip()

    if choice == "1":
        value = input("Введите время в формате ЧЧ:ММ:СС: ")
        if is_valid_time(value):
            print("Время указано верно.")
        else:
            print("Некорректное время.")
    elif choice == "2":
        path = input("Введите путь к текстовому файлу (UTF-8): ").strip()
        try:
            with open(path, encoding="utf-8-sig") as file:
                times = find_times(file.read())
        except UnicodeDecodeError:
            print("Не удалось прочитать текст. Нужен файл в кодировке UTF-8.")
            return
        except OSError as error:
            print(f"Не удалось открыть или прочитать файл: {error}")
            return

        if times:
            print("Найденное время:")
            for value in times:
                print(value)
        else:
            print("Время не найдено.")
    else:
        print("Нужно выбрать 1 или 2.")


if __name__ == "__main__":
    main()
