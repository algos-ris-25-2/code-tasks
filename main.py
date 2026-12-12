import random

def validate_johnson_algorithm(tasks_count, min_value, max_value, afk) -> None:
    """ Проверяет корректность входных параметров для генератора конвейерной задачи:
    tasks_count является целым числом не меньше 1, min_value и max_value —
    целыми числами не меньше 1 (где min_value <= max_value), а afk — целым
    числом в диапазоне от 0 до tasks_count - 1, причём при равенстве границ
    длительности afk должно быть равно 0

    :param tasks_count: входные данные (количество заданий)
    :param min_value: входные данные (нижняя граница длительности этапов)
    :param max_value: входные данные (верхняя граница длительности этапов)
    :param afk: входные данные (количество простоев второго исполнителя)
    :raises Exception: если параметры не являются целыми числами, выходят за
    допустимые границы или заданное число простоев недостижимо
    """
    if (
            isinstance(tasks_count, bool)
            or isinstance(afk, bool)
            or isinstance(min_value, bool)
            or isinstance(max_value, bool)
            or not isinstance(tasks_count, int)
            or not isinstance(afk, int)
            or not isinstance(min_value, int)
            or not isinstance(max_value, int)
    ):
        raise Exception("Число должно быть целым")
    if tasks_count < 1:
        raise Exception("n должно быть >= 1")
    if max_value < min_value or min_value < 1:
        raise Exception("Верхняя граница должна быть больше нижней, и они обе должны быть >= 1")
    if afk < 0:
        raise Exception("k должно быть >= 0")
    if afk > tasks_count - 1:
        raise Exception("Простоев должно быть меньше, чем заданий")
    if min_value == max_value and afk > 0:
        raise Exception("При одинаковой длительности всех этапов простои невозможны")

def johnson_schedule(tasks: list[tuple[int, int]]) -> list[tuple[int, int]]:
    """Строит оптимальное расписание по алгоритму Джонсона"""
    first_group = [(t1, t2) for t1, t2 in tasks if t1 <= t2]
    second_group = [(t2, t1) for t1, t2 in tasks if t1 > t2]
    first_group.sort()
    second_group.sort(reverse=True)
    return first_group + [(t1, t2) for t2, t1 in second_group]

def count_afk(ordered_tasks: list[tuple[int, int]]) -> int:
    """Считает количество простоев второго исполнителя, не считая начальный"""
    if not ordered_tasks:
        return 0
    time1 = ordered_tasks[0][0]
    time2 = time1 + ordered_tasks[0][1]
    afk = 0
    for t1, t2 in ordered_tasks[1:]:
        time1 += t1
        if time1 > time2:
            afk += 1
            time2 = time1 + t2
        else:
            time2 += t2
    return afk

def generate_conveyor_tasks(tasks_count: int, min_value: int, max_value: int, afk: int) -> list[tuple[int, int]]:
    """Генерирует список заданий (t1, t2) с заданным числом простоев по алгоритму Джонсона.
    :param tasks_count: количество заданий (целое число >= 1)
    :param min_value: минимальная длительность этапа (целое число >= 1)
    :param max_value: максимальная длительность этапа (целое число >= min_value)
    :param afk: требуемое число простоев 2-го исполнителя
    :raises Exception: если параметры некорректны или такое число простоев недостижимо
    :return: список кортежей (t1, t2)
    """
    validate_johnson_algorithm(tasks_count, min_value, max_value, afk)
    max_attempts = 10000
    for _ in range(max_attempts):
        tasks = [(random.randint(min_value, max_value), random.randint(min_value, max_value)) for _ in range(tasks_count)]
        optimal_order = johnson_schedule(tasks)
        if count_afk(optimal_order) == afk:
            return tasks
    raise Exception(f"Не удалось подобрать набор из {tasks_count} заданий с {afk} простоями в диапазоне [{min_value}, {max_value}]")

def main():
    tasks_count = 6
    min_value = 1
    max_value = 10
    afk = 2

    tasks = generate_conveyor_tasks(tasks_count, min_value, max_value, afk)
    for i in tasks:
        print(i)

if __name__ == "__main__":
    main()
