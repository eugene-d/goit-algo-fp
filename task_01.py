from typing import Optional
from colorama import init, Fore, Style

init()


class Node:
    def __init__(self, value: int) -> None:
        self.value = value
        self.next: Optional[Node] = None


def reverse(head: Optional[Node]) -> Optional[Node]:
    """
    Розвертає однозв'язний список у зворотному порядку.

    >>> head = from_list([1, 2, 3])
    >>> reversed_head = reverse(head)
    >>> to_list(reversed_head)
    [3, 2, 1]

    >>> reverse(None) is None
    True

    >>> head = from_list([1])
    >>> reversed_head = reverse(head)
    >>> to_list(reversed_head)
    [1]
    """
    if not head or not head.next:
        return head

    prev: Optional[Node] = None
    current: Optional[Node] = head

    while current:
        next_node = current.next
        current.next = prev
        prev = current
        current = next_node

    return prev


def merge_sorted(a: Optional[Node], b: Optional[Node]) -> Optional[Node]:
    """
    Об'єднує два відсортовані однозв'язні списки в один відсортований список.

    >>> a = from_list([1, 3, 5])
    >>> b = from_list([2, 4, 6])
    >>> merged = merge_sorted(a, b)
    >>> to_list(merged)
    [1, 2, 3, 4, 5, 6]

    >>> a = from_list([])
    >>> b = from_list([1, 2])
    >>> merged = merge_sorted(a, b)
    >>> to_list(merged)
    [1, 2]

    >>> a = from_list([1, 1, 2])
    >>> b = from_list([1, 2, 3])
    >>> merged = merge_sorted(a, b)
    >>> to_list(merged)
    [1, 1, 1, 2, 2, 3]
    """
    if not a:
        return b
    if not b:
        return a

    dummy = Node(0)
    current = dummy

    while a and b:
        if a.value <= b.value:
            current.next = a
            a = a.next
        else:
            current.next = b
            b = b.next
        current = current.next

    current.next = a if a else b

    return dummy.next


def merge_sort(head: Optional[Node]) -> Optional[Node]:
    """
    Сортує однозв'язний список використовуючи алгоритм merge sort.

    >>> head = from_list([3, 1, 4, 1, 5, 9, 2, 6])
    >>> sorted_head = merge_sort(head)
    >>> to_list(sorted_head)
    [1, 1, 2, 3, 4, 5, 6, 9]

    >>> merge_sort(None) is None
    True

    >>> head = from_list([1])
    >>> sorted_head = merge_sort(head)
    >>> to_list(sorted_head)
    [1]

    >>> head = from_list([2, 1])
    >>> sorted_head = merge_sort(head)
    >>> to_list(sorted_head)
    [1, 2]
    """
    if not head or not head.next:
        return head

    slow = head
    fast = head
    prev = None

    while fast and fast.next:
        prev = slow
        slow = slow.next
        fast = fast.next.next

    if prev:
        prev.next = None

    left = merge_sort(head)
    right = merge_sort(slow)

    return merge_sorted(left, right)


def from_list(values: list[int]) -> Optional[Node]:
    if not values:
        return None

    head = Node(values[0])
    current = head

    for value in values[1:]:
        current.next = Node(value)
        current = current.next

    return head


def to_list(head: Optional[Node]) -> list[int]:
    result = []
    current = head

    while current:
        result.append(current.value)
        current = current.next

    return result


def print_list(head: Optional[Node]) -> None:
    if not head:
        print("Порожній список")
        return

    values = to_list(head)
    print(" -> ".join(map(str, values)))


def demo_reverse():
    print(f"{Fore.CYAN}=== Функція reverse ==={Style.RESET_ALL}")

    # Порожній список
    print(f"{Fore.YELLOW}reverse(None):{Style.RESET_ALL} {Fore.GREEN}{reverse(None) is None}{Style.RESET_ALL}")

    # Один елемент
    single = from_list([42])
    reversed_single = reverse(single)
    print(f"{Fore.YELLOW}reverse([42]):{Style.RESET_ALL} {Fore.GREEN}{to_list(reversed_single)}{Style.RESET_ALL}")

    # Кілька елементів
    multi = from_list([1, 2, 3, 4, 5])
    reversed_multi = reverse(multi)
    print(f"{Fore.YELLOW}reverse([1,2,3,4,5]):{Style.RESET_ALL} {Fore.GREEN}{to_list(reversed_multi)}{Style.RESET_ALL}")

    # Два елементи
    two = from_list([1, 2])
    reversed_two = reverse(two)
    print(f"{Fore.YELLOW}reverse([1,2]):{Style.RESET_ALL} {Fore.GREEN}{to_list(reversed_two)}{Style.RESET_ALL}")

    print()


def demo_merge_sorted():
    print(f"{Fore.CYAN}=== Функція merge_sorted ==={Style.RESET_ALL}")

    # Обидва списки не порожні
    a = from_list([1, 3, 5])
    b = from_list([2, 4, 6])
    merged = merge_sorted(a, b)
    print(f"{Fore.YELLOW}merge([1,3,5], [2,4,6]):{Style.RESET_ALL} {Fore.GREEN}{to_list(merged)}{Style.RESET_ALL}")

    # Один список порожній
    a = from_list([])
    b = from_list([1, 2, 3])
    merged = merge_sorted(a, b)
    print(f"{Fore.YELLOW}merge([], [1,2,3]):{Style.RESET_ALL} {Fore.GREEN}{to_list(merged)}{Style.RESET_ALL}")

    # Другий список порожній
    a = from_list([1, 2, 3])
    b = from_list([])
    merged = merge_sorted(a, b)
    print(f"{Fore.YELLOW}merge([1,2,3], []):{Style.RESET_ALL} {Fore.GREEN}{to_list(merged)}{Style.RESET_ALL}")

    # Списки з дублікатами (тест стабільності)
    a = from_list([1, 1, 3])
    b = from_list([1, 2, 3])
    merged = merge_sorted(a, b)
    print(f"{Fore.YELLOW}merge([1,1,3], [1,2,3]):{Style.RESET_ALL} {Fore.GREEN}{to_list(merged)}{Style.RESET_ALL}")

    # Списки різної довжини
    a = from_list([1, 5])
    b = from_list([2, 3, 4, 6, 7])
    merged = merge_sorted(a, b)
    print(f"{Fore.YELLOW}merge([1,5], [2,3,4,6,7]):{Style.RESET_ALL} {Fore.GREEN}{to_list(merged)}{Style.RESET_ALL}")

    print()


def demo_merge_sort():
    print(f"{Fore.CYAN}=== Функція merge_sort ==={Style.RESET_ALL}")

    # Порожній список
    print(f"{Fore.YELLOW}sort(None):{Style.RESET_ALL} {Fore.GREEN}{merge_sort(None) is None}{Style.RESET_ALL}")

    # Один елемент
    single = from_list([42])
    sorted_single = merge_sort(single)
    print(f"{Fore.YELLOW}sort([42]):{Style.RESET_ALL} {Fore.GREEN}{to_list(sorted_single)}{Style.RESET_ALL}")

    # Вже відсортований
    sorted_list = from_list([1, 2, 3, 4, 5])
    sorted_result = merge_sort(sorted_list)
    print(f"{Fore.YELLOW}sort([1,2,3,4,5]):{Style.RESET_ALL} {Fore.GREEN}{to_list(sorted_result)}{Style.RESET_ALL}")

    # Зворотний порядок
    reverse_list = from_list([5, 4, 3, 2, 1])
    sorted_result = merge_sort(reverse_list)
    print(f"{Fore.YELLOW}sort([5,4,3,2,1]):{Style.RESET_ALL} {Fore.GREEN}{to_list(sorted_result)}{Style.RESET_ALL}")

    # Випадковий порядок
    random_list = from_list([3, 1, 4, 1, 5, 9, 2, 6])
    sorted_result = merge_sort(random_list)
    print(f"{Fore.YELLOW}sort([3,1,4,1,5,9,2,6]):{Style.RESET_ALL} {Fore.GREEN}{to_list(sorted_result)}{Style.RESET_ALL}")

    # Дублікати
    duplicates = from_list([2, 1, 3, 1, 2])
    sorted_result = merge_sort(duplicates)
    print(f"{Fore.YELLOW}sort([2,1,3,1,2]):{Style.RESET_ALL} {Fore.GREEN}{to_list(sorted_result)}{Style.RESET_ALL}")

    # Два елементи
    two = from_list([2, 1])
    sorted_result = merge_sort(two)
    print(f"{Fore.YELLOW}sort([2,1]):{Style.RESET_ALL} {Fore.GREEN}{to_list(sorted_result)}{Style.RESET_ALL}")

if __name__ == "__main__":
    print()
    print(f"{Fore.MAGENTA}{Style.BRIGHT}Завдання 1: Структури даних. Сортування. Робота з однозв'язним списком{Style.RESET_ALL}")
    print(f"{Fore.CYAN}=" * 70 + f"{Style.RESET_ALL}")

    demo_reverse()
    demo_merge_sorted()
    demo_merge_sort()

    print(f"{Fore.CYAN}=" * 70 + f"{Style.RESET_ALL}")
    print()
    print(f"{Fore.GREEN}{Style.BRIGHT}Завершено!{Style.RESET_ALL}")
