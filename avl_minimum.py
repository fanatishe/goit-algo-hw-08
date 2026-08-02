class AVLNode:
    """Вузол AVL-дерева."""

    def __init__(self, key):
        self.key = key
        self.height = 1
        self.left = None
        self.right = None

    def __str__(self, level=0, prefix="Root: "):
        """Повертає дерево у вигляді структурованого тексту."""
        ret = "\t" * level + prefix + str(self.key) + "\n"

        if self.left:
            ret += self.left.__str__(level + 1, "L--- ")

        if self.right:
            ret += self.right.__str__(level + 1, "R--- ")

        return ret


def get_height(node):
    """Повертає висоту вузла або 0, якщо вузол відсутній."""
    if not node:
        return 0

    return node.height


def get_balance(node):
    """Повертає баланс вузла AVL-дерева."""
    if not node:
        return 0

    return get_height(node.left) - get_height(node.right)


def left_rotate(z):
    """Виконує лівий поворот дерева."""
    y = z.right
    T2 = y.left

    y.left = z
    z.right = T2

    z.height = 1 + max(get_height(z.left), get_height(z.right))
    y.height = 1 + max(get_height(y.left), get_height(y.right))

    return y


def right_rotate(y):
    """Виконує правий поворот дерева."""
    x = y.left
    T3 = x.right

    x.right = y
    y.left = T3

    y.height = 1 + max(get_height(y.left), get_height(y.right))
    x.height = 1 + max(get_height(x.left), get_height(x.right))

    return x


def min_value_node(node):
    """
    Знаходить вузол з найменшим значенням.

    У AVL-дереві, як і в звичайному бінарному
    дереві пошуку, найменший елемент знаходиться
    у крайньому лівому вузлі.
    """
    if node is None:
        raise ValueError("Неможливо знайти мінімум у порожньому дереві.")

    current = node

    while current.left is not None:
        current = current.left

    return current


def find_min(root):
    """
    Повертає найменше значення в AVL-дереві.

    Складність алгоритму: O(h), де h — висота дерева.
    Для AVL-дерева h = O(log n).
    """
    return min_value_node(root).key


def insert(root, key):
    """Вставляє ключ в AVL-дерево."""
    if root is None:
        return AVLNode(key)

    if key < root.key:
        root.left = insert(root.left, key)
    elif key > root.key:
        root.right = insert(root.right, key)
    else:
        # Дублікати не додаємо.
        return root

    root.height = 1 + max(get_height(root.left), get_height(root.right))

    balance = get_balance(root)

    # Left Left
    if balance > 1 and key < root.left.key:
        return right_rotate(root)

    # Left Right
    if balance > 1 and key > root.left.key:
        root.left = left_rotate(root.left)
        return right_rotate(root)

    # Right Right
    if balance < -1 and key > root.right.key:
        return left_rotate(root)

    # Right Left
    if balance < -1 and key < root.right.key:
        root.right = right_rotate(root.right)
        return left_rotate(root)

    return root


def delete_node(root, key):
    """Видаляє ключ з AVL-дерева."""
    if not root:
        return root

    if key < root.key:
        root.left = delete_node(root.left, key)

    elif key > root.key:
        root.right = delete_node(root.right, key)

    else:
        # Вузол має не більше одного нащадка.
        if root.left is None:
            return root.right

        if root.right is None:
            return root.left

        # Вузол має двох нащадків.
        # Знаходимо найменший елемент у правому піддереві.
        temp = min_value_node(root.right)
        root.key = temp.key
        root.right = delete_node(root.right, temp.key)

    if not root:
        return root

    root.height = 1 + max(get_height(root.left), get_height(root.right))

    balance = get_balance(root)

    # Left Left
    if balance > 1 and get_balance(root.left) >= 0:
        return right_rotate(root)

    # Left Right
    if balance > 1 and get_balance(root.left) < 0:
        root.left = left_rotate(root.left)
        return right_rotate(root)

    # Right Right
    if balance < -1 and get_balance(root.right) <= 0:
        return left_rotate(root)

    # Right Left
    if balance < -1 and get_balance(root.right) > 0:
        root.right = right_rotate(root.right)
        return left_rotate(root)

    return root


def main():
    """Основна функція для демонстрації роботи алгоритму."""
    try:
        root = None

        keys = [10, 20, 30, 25, 28, 27, -1]

        # Побудова AVL-дерева.
        for key in keys:
            root = insert(root, key)

        print("Побудоване AVL-дерево:")
        print(root)

        # Пошук мінімального елемента.
        minimum = find_min(root)

        print("Найменше значення в AVL-дереві:", minimum)

        # Перевірка результату.
        expected_minimum = min(keys)

        if minimum == expected_minimum:
            print("Перевірка пройдена успішно.")
        else:
            print(f"Помилка: очікувалося {expected_minimum}, отримано {minimum}.")

        # Перевіримо алгоритм після видалення елементів.
        keys_to_delete = [10, 27]

        for key in keys_to_delete:
            root = delete_node(root, key)

        print("\nAVL-дерево після видалення 10 та 27:")
        print(root)

        minimum = find_min(root)
        expected_minimum = min(-1, 20, 30, 25, 28)

        print("Найменше значення після видалення:", minimum)

        assert minimum == expected_minimum
        print("Повторна перевірка пройдена успішно.")

    except (TypeError, ValueError) as error:
        print(f"Помилка вхідних даних: {error}")
    except RecursionError:
        print("Помилка: занадто велика глибина рекурсії.")
    except Exception as error:
        print(f"Непередбачена помилка: {error}")


if __name__ == "__main__":
    main()
