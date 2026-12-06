"""Тесты для проверки и поиска времени."""

import unittest

from time_validator import find_times, is_valid_time


class TestTimeValidator(unittest.TestCase):
    def test_valid_times(self):
        values = ("00:00:00", "08:05:09", "19:59:59", "20:00:00", "23:59:59")
        for value in values:
            with self.subTest(value=value):
                self.assertTrue(is_valid_time(value))

    def test_values_out_of_range(self):
        for value in ("24:00:00", "12:60:00", "12:00:60", "99:99:99"):
            with self.subTest(value=value):
                self.assertFalse(is_valid_time(value))

    def test_wrong_format(self):
        values = (
            "", "9:05:03", "09:5:03", "09:05:3", "09-05-03",
            "09:05", " 09:05:03", "09:05:03\n", "Старт 09:05:03",
        )
        for value in values:
            with self.subTest(value=value):
                self.assertFalse(is_valid_time(value))

    def test_find_times_in_text(self):
        text = "Старт:08:00:12, ошибка в 24:00:00.\n(08:01:33) и 08:00:12."
        expected = ["08:00:12", "08:01:33", "08:00:12"]
        self.assertEqual(find_times(text), expected)

    def test_skip_parts_of_longer_values(self):
        values = (
            "123:45:56", "12:34:567", "12:34:56:78", "99:12:34:56",
            "id12:34:56", "12:34:56abc",
        )
        for text in values:
            with self.subTest(text=text):
                self.assertEqual(find_times(text), [])

    def test_no_matches(self):
        for text in ("", "Сообщение без времени", "24:00:00 и 18:59:60"):
            with self.subTest(text=text):
                self.assertEqual(find_times(text), [])


if __name__ == "__main__":
    unittest.main()
