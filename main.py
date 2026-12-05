def stars_and_bars(n: int, k: int) -> list[str]:
    """Возвращает все представления распределений k одинаковых предметов
    по n различимым ящикам в формате «звёзды и перегородки».
    Реализована рекурсивно.

    Каждая строка состоит из k символов '*' и n-1 символа '|', без пробелов.
    Пустые ящики допускаются. Порядок строк в списке не регламентируется.

    :param n: число ящиков, целое не меньше 1
    :param k: число предметов, целое неотрицательное
    :raises Exception: если n или k не являются такими числами
    :return: список строк
    """
    validation(n, k)
    return _stars_and_bars(n, k)


def _stars_and_bars(n: int, k: int) -> list[str]:
    """Возвращает все представления распределений k одинаковых предметов
    по n различимым ящикам в формате «звёзды и перегородки».
    Реализована рекурсивно.

    Каждая строка состоит из k символов '*' и n-1 символа '|', без пробелов.
    Пустые ящики допускаются. Порядок строк в списке не регламентируется.

    :param n: валидное число ящиков, целое не меньше 1
    :param k: валидное число предметов, целое неотрицательное
    :return: список строк
    """
    if n == 1:
        return ["*" * k]
    result = []
    for stars_counter in range(k + 1):
        for remaining in _stars_and_bars(n - 1, k - stars_counter):
            result.append("*" * stars_counter + "|" + remaining)
    return result


def validation(n, k) -> None:
    """Проверяет, что параметр n является целым числом не меньше 1,
    а параметр k - целым неотрицательным числом

    :param n: входные данные
    :param k: входные данные
    :raises Exception: если n не является целым числом или меньше 1 или
    k не является целым или отрицательно
    """
    if not isinstance(n, int) or isinstance(n, bool):
        raise Exception("n должно являться целым числом")
    if not isinstance(k, int) or isinstance(k, bool):
        raise Exception("k должно являться целым числом")
    if n < 1:
        raise Exception("Значение n должно быть не менее 1")
    if k < 0:
        raise Exception("Значение k должно быть неотрицательным")


def main():
    n = 3
    k = 2
    print(f"Распределения {k} предметов по {n} ящикам:")
    for item in stars_and_bars(n, k):
        print(item)


if __name__ == "__main__":
    main()

