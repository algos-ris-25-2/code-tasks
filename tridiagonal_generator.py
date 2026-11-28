import math
import random


def format_fraction(numerator: int, denominator: int) -> int | str:
    """Сокращает дробь и возвращает целое число или строку 'p/q'."""
    if denominator < 0:
        numerator, denominator = -numerator, -denominator

    common = math.gcd(abs(numerator), denominator)
    numerator //= common
    denominator //= common

    if denominator == 1:
        return numerator
    return f"{numerator}/{denominator}"


def generate_determinant(min_root: int, max_root: int) -> dict:
    """Генерирует условие и ответ для задачи о ленточном определителе.

    :param min_root: нижняя граница диапазона целых корней
    :param max_root: верхняя граница диапазона целых корней
    :return: словарь с параметрами матрицы (a, b, c), корнями и коэффициентами
    """
    if (
        not isinstance(min_root, int)
        or not isinstance(max_root, int)
        or isinstance(min_root, bool)
        or isinstance(max_root, bool)
    ):
        raise TypeError("Границы диапазона должны быть целыми числами")
    if min_root > max_root:
        raise ValueError("Нижняя граница не может быть больше верхней")

    valid_roots = [r for r in range(min_root, max_root + 1) if r != 0]
    if not valid_roots:
        raise ValueError("В заданном диапазоне нет ненулевых целых корней")

    abs_min = abs(min_root)
    abs_max = abs(max_root)
    max_diag = max(abs_min, abs_max)
    if max_diag < 10:
        max_diag = 10

    for _ in range(1000):
        lambda1 = random.choice(valid_roots)
        lambda2 = random.choice(valid_roots)

        a = lambda1 + lambda2
        bc = lambda1 * lambda2

        divisors = [
            d
            for d in range(-max_diag, max_diag + 1)
            if d != 0 and bc % d == 0 and abs(bc // d) <= max_diag
        ]
        if not divisors:
            continue

        b = random.choice(divisors)
        c = bc // b

        if lambda1 != lambda2:
            denominator = abs(lambda1 - lambda2) // math.gcd(
                abs(lambda1), abs(lambda1 - lambda2)
            )
            if denominator > 6 and len(valid_roots) > 2:
                continue

            a1 = format_fraction(lambda1, lambda1 - lambda2)
            a2 = format_fraction(lambda2, lambda2 - lambda1)
            return {
                "a": a,
                "b": b,
                "c": c,
                "roots": (lambda1, lambda2),
                "coefficients": (a1, a2),
            }
        else:
            return {
                "a": a,
                "b": b,
                "c": c,
                "roots": (lambda1, lambda2),
                "coefficients": (1, 1),
            }


if __name__ == "__main__":
    task = generate_determinant(-10, 10)
    print(task)
