import itertools
import math
import random
import unittest

from main import stars_and_bars


def _reference_stars_and_bars(n: int, k: int) -> list[str]:
    """Итеративная реализация для проверки рекурсивной функции.
    Перебирает все n чисел от 0 до k с суммой k и строит по ним строки.
    """
    expected = []
    for counts in itertools.product(range(k + 1), repeat=n):
        if sum(counts) == k:
            expected.append("|".join("*" * c for c in counts))
    return expected

class TestStarsAndBars(unittest.TestCase):
    """Набор тестов для проверки функции генерации строк «звёзды
    и перегородки»"""

    def test_none(self):
        """Проверяет, что функция выбрасывает исключение при передаче None"""
        self.assertRaises(Exception, stars_and_bars, None, 2)
        self.assertRaises(Exception, stars_and_bars, 2, None)

    def test_invalid_n(self):
        """Проверяет, что функция выбрасывает исключение при n меньше 1"""
        for n in (0, -1):
            with self.subTest(n=n):
                self.assertRaises(Exception, stars_and_bars, n, 2)

    def test_negative_k(self):
        """Проверяет, что функция выбрасывает исключение при отрицательном k"""
        self.assertRaises(Exception, stars_and_bars, 3, -1)

    def test_one_box(self):
        """Проверяет единственную строку при одном ящике"""
        self.assertEqual(stars_and_bars(1, 3), ["***"])
        self.assertEqual(stars_and_bars(1, 0), [""])

    def test_zero_items(self):
        """Проверяет распределение нуля предметов: только перегородки"""
        self.assertEqual(stars_and_bars(3, 0), ["||"])

    def test_two_boxes_two_items(self):
        """Проверяет все строки для двух ящиков и двух предметов"""
        self.assertCountEqual(stars_and_bars(2, 2), ["**|", "*|*", "|**"])

    def test_three_boxes_one_item(self):
        """Проверяет все строки для трёх ящиков и одного предмета"""
        self.assertCountEqual(stars_and_bars(3, 1), ["*||", "|*|", "||*"])

    def test_bool_parameters(self):
        """Проверяет, что функция выбрасывает исключения при передаче
        bool в качестве n и k"""
        for val in (True, False):
            with self.subTest(n=val):
                self.assertRaises(Exception, stars_and_bars, val, 2)
            with self.subTest(k=val):
                self.assertRaises(Exception, stars_and_bars, 2, val)

    def test_float_parameters(self):
        """Проверяет, что функция выбрасывает исключения при передаче
        float в качестве n и k"""
        for val in (2.0, 1.52, -3.33):
            with self.subTest(n=val):
                self.assertRaises(Exception, stars_and_bars, val, 2)
            with self.subTest(k=val):
                self.assertRaises(Exception, stars_and_bars, 2, val)

    def test_string_parameters(self):
        """Проверяет, что функция выбрасывает исключения при передаче
        string в качестве n и k"""
        for val in ("1", "0", "abc", ""):
            with self.subTest(n=val):
                self.assertRaises(Exception, stars_and_bars, val, 2)
            with self.subTest(k=val):
                self.assertRaises(Exception, stars_and_bars, 2, val)

    def test_random_combinations_count(self):
        """Проверяет совпадение числа строк с формулой C^(k)_(n+k-1)"""
        for _ in range(10):
            n = random.randint(1, 10)
            k = random.randint(0, 10)
            with self.subTest(n=n, k=k):
                result = stars_and_bars(n, k)
                expected_count = math.comb(n + k - 1, k)
                self.assertEqual(len(result), expected_count)

    def test_random_uniqueness(self):
        """Проверяет уникальность всех сгенерированных строк через set"""
        for _ in range(10):
            n = random.randint(1, 10)
            k = random.randint(0, 10)
            with self.subTest(n=n, k=k):
                result = stars_and_bars(n, k)
                self.assertEqual(len(result), len(set(result)))

    def test_random_valid_characters(self):
        """Проверяет, что строки состоят только из '*' и '|'"""
        for _ in range(10):
            n = random.randint(1, 10)
            k = random.randint(0, 10)
            with self.subTest(n=n, k=k):
                result = stars_and_bars(n, k)
                for s in result:
                    stars_count = s.count("*")
                    bars_count = s.count("|")
                    self.assertEqual(stars_count + bars_count, len(s))
                    self.assertEqual(stars_count, k)
                    self.assertEqual(bars_count, n - 1)

    def test_random_matches_reference_output(self):
        """Проверяет, что вывод stars_and_bars совпадает с нужным"""
        for _ in range(10):
            n = random.randint(1, 10)
            k = random.randint(0, 10)
            with self.subTest(n=n, k=k):
                actual = stars_and_bars(n, k)
                expected = _reference_stars_and_bars(n, k)
                self.assertCountEqual(actual, expected)


if __name__ == "__main__":
    unittest.main()
