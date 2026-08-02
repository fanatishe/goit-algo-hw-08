import heapq


def min_connection_cost(cables: list[int]) -> int:
    """
    Знаходить мінімальну загальну вартість об'єднання кабелів.

    На кожному кроці об'єднуються два найкоротші кабелі.
    Вартість такого з'єднання дорівнює сумі їх довжин.

    Args:
        cables: Список довжин кабелів.

    Returns:
        Мінімальна загальна вартість з'єднання всіх кабелів.

    Raises:
        ValueError: Якщо список порожній або містить
                    недодатні довжини кабелів.
        TypeError: Якщо довжини кабелів не є числами.
    """
    if not cables:
        raise ValueError("Список кабелів не може бути порожнім.")

    if any(not isinstance(cable, (int, float)) for cable in cables):
        raise TypeError("Довжини кабелів повинні бути числами.")

    if any(cable <= 0 for cable in cables):
        raise ValueError("Довжини кабелів повинні бути додатними.")

    # Створюємо мін-купу.
    heap = cables.copy()
    heapq.heapify(heap)

    total_cost = 0

    # Об'єднуємо кабелі, поки не залишиться один.
    while len(heap) > 1:
        first = heapq.heappop(heap)
        second = heapq.heappop(heap)

        new_cable = first + second
        total_cost += new_cable

        # Повертаємо новий кабель у купу.
        heapq.heappush(heap, new_cable)

    return total_cost


def run_tests() -> None:
    """Перевіряє правильність роботи функції."""
    test_cases = [
        ([1, 2, 3], 9),
        ([1, 2, 3, 4], 19),
        ([5, 10, 15, 20], 95),
        ([10, 10, 10], 50),
        ([7], 0),
    ]

    for cables, expected in test_cases:
        result = min_connection_cost(cables)

        assert result == expected, (
            f"Помилка: для {cables} очікувалося {expected}, отримано {result}"
        )

    print("Усі тести пройдено успішно.")


def main() -> None:
    """Основна функція програми."""
    try:
        cables = [1, 2, 3, 4]

        result = min_connection_cost(cables)

        print(f"Кабелі: {cables}")
        print(f"Мінімальна загальна вартість: {result}")

        # Запуск автоматичних перевірок.
        run_tests()

    except (ValueError, TypeError) as error:
        print(f"Помилка: {error}")
    except AssertionError as error:
        print(f"Помилка тестування: {error}")


if __name__ == "__main__":
    main()
