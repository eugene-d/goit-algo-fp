from colorama import init, Fore, Style

init()


def greedy_algorithm(items, budget):
    """
    Жадібний алгоритм для вибору страв з максимальною калорійністю в межах бюджету.

    Алгоритм обчислює співвідношення калорії/вартість для кожної страви,
    сортує їх за спаданням ефективності та жадібно вибирає страви.

    """
    efficiency = []
    for name, data in items.items():
        ratio = data["calories"] / data["cost"]
        efficiency.append((name, ratio, data["cost"], data["calories"]))

    efficiency.sort(key=lambda x: x[1], reverse=True)

    selected_items = []
    total_cost = 0
    total_calories = 0

    for name, ratio, cost, calories in efficiency:
        if total_cost + cost <= budget:
            selected_items.append(name)
            total_cost += cost
            total_calories += calories

    return selected_items, total_calories


def dynamic_programming(items, budget):
    """
    Алгоритм динамічного програмування для знаходження оптимального набору страв.

    Використовує підхід задачі про рюкзак для гарантованого знаходження
    оптимального рішення з максимальною калорійністю.

    """
    item_list = list(items.items())
    n = len(item_list)

    dp = [[0 for _ in range(budget + 1)] for _ in range(n + 1)]

    for i in range(1, n + 1):
        name, data = item_list[i-1]
        cost = data["cost"]
        calories = data["calories"]

        for w in range(budget + 1):
            dp[i][w] = dp[i-1][w]

            if cost <= w:
                dp[i][w] = max(dp[i][w], dp[i-1][w-cost] + calories)

    selected_items = []
    w = budget
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i-1][w]:
            name, data = item_list[i-1]
            selected_items.append(name)
            w -= data["cost"]

    return selected_items, dp[n][budget]


def compare_algorithms(items, budget):
    print(f"{Fore.CYAN}{Style.BRIGHT}Бюджет: {budget} грн{Style.RESET_ALL}")
    print(f"{Fore.CYAN}" + "-" * 50 + f"{Style.RESET_ALL}")

    greedy_items, greedy_calories = greedy_algorithm(items, budget)
    greedy_cost = sum(items[item]["cost"] for item in greedy_items)

    print(f"{Fore.YELLOW}{Style.BRIGHT}Жадібний алгоритм:{Style.RESET_ALL}")
    print(f"{Fore.YELLOW}Вибрані страви:{Style.RESET_ALL} {greedy_items}")
    print(f"{Fore.YELLOW}Загальна вартість:{Style.RESET_ALL} {Fore.GREEN}{greedy_cost} грн{Style.RESET_ALL}")
    print(f"{Fore.YELLOW}Загальна калорійність:{Style.RESET_ALL} {Fore.GREEN}{greedy_calories} кал{Style.RESET_ALL}")
    print()

    dp_items, dp_calories = dynamic_programming(items, budget)
    dp_cost = sum(items[item]["cost"] for item in dp_items)

    print(f"{Fore.BLUE}{Style.BRIGHT}Динамічне програмування:{Style.RESET_ALL}")
    print(f"{Fore.BLUE}Вибрані страви:{Style.RESET_ALL} {dp_items}")
    print(f"{Fore.BLUE}Загальна вартість:{Style.RESET_ALL} {Fore.GREEN}{dp_cost} грн{Style.RESET_ALL}")
    print(f"{Fore.BLUE}Загальна калорійність:{Style.RESET_ALL} {Fore.GREEN}{dp_calories} кал{Style.RESET_ALL}")
    print()

    print(f"{Fore.MAGENTA}{Style.BRIGHT}Порівняння:{Style.RESET_ALL}")
    diff = dp_calories - greedy_calories
    print(f"{Fore.MAGENTA}Різниця в калорійності:{Style.RESET_ALL} {Fore.WHITE}{diff} кал{Style.RESET_ALL}")
    if dp_calories > greedy_calories:
        print(f"{Fore.GREEN}✓ Динамічне програмування дає кращий результат{Style.RESET_ALL}")
    elif greedy_calories == dp_calories:
        print(f"{Fore.YELLOW}= Обидва алгоритми дають однаковий результат{Style.RESET_ALL}")
    else:
        print(f"{Fore.GREEN}✓ Жадібний алгоритм дає кращий результат{Style.RESET_ALL}")


def analyze_efficiency(items):
    """Аналізує ефективність страв (калорії/вартість)"""
    print(f"{Fore.CYAN}{Style.BRIGHT}Аналіз ефективності страв (калорії на одиницю вартості):{Style.RESET_ALL}")
    print(f"{Fore.CYAN}" + "-" * 55 + f"{Style.RESET_ALL}")

    efficiency_data = []
    for name, data in items.items():
        ratio = data["calories"] / data["cost"]
        efficiency_data.append((name, ratio, data["cost"], data["calories"]))

    efficiency_data.sort(key=lambda x: x[1], reverse=True)

    for i, (name, ratio, cost, calories) in enumerate(efficiency_data):
        if i == 0:
            color = Fore.GREEN
        elif i == len(efficiency_data) - 1:
            color = Fore.RED
        else:
            color = Fore.YELLOW
        print(f"{color}{name:12}: {ratio:.2f} кал/грн{Style.RESET_ALL} (вартість: {cost}, калорії: {calories})")
    print()


def test_edge_cases(items):
    print(f"{Fore.RED}{Style.BRIGHT}Тестування крайніх випадків:{Style.RESET_ALL}")
    print(f"{Fore.RED}" + "-" * 30 + f"{Style.RESET_ALL}")

    # Нульовий бюджет
    print(f"{Fore.YELLOW}Нульовий бюджет:{Style.RESET_ALL}")
    greedy_result = greedy_algorithm(items, 0)
    dp_result = dynamic_programming(items, 0)
    print(f"  Жадібний: {Fore.GREEN}{greedy_result}{Style.RESET_ALL}")
    print(f"  DP: {Fore.GREEN}{dp_result}{Style.RESET_ALL}")
    print()

    # Дуже малий бюджет (менше найдешевшої страви)
    print(f"{Fore.YELLOW}Малий бюджет (5 грн):{Style.RESET_ALL}")
    greedy_result = greedy_algorithm(items, 5)
    dp_result = dynamic_programming(items, 5)
    print(f"  Жадібний: {Fore.GREEN}{greedy_result}{Style.RESET_ALL}")
    print(f"  DP: {Fore.GREEN}{dp_result}{Style.RESET_ALL}")
    print()

    # Порожній набір страв
    print(f"{Fore.YELLOW}Порожній набір страв:{Style.RESET_ALL}")
    empty_items = {}
    greedy_result = greedy_algorithm(empty_items, 100)
    dp_result = dynamic_programming(empty_items, 100)
    print(f"  Жадібний: {Fore.GREEN}{greedy_result}{Style.RESET_ALL}")
    print(f"  DP: {Fore.GREEN}{dp_result}{Style.RESET_ALL}")
    print()


if __name__ == "__main__":
    items = {
        "pizza": {"cost": 50, "calories": 300},
        "hamburger": {"cost": 40, "calories": 250},
        "hot-dog": {"cost": 30, "calories": 200},
        "pepsi": {"cost": 10, "calories": 100},
        "cola": {"cost": 15, "calories": 220},
        "potato": {"cost": 25, "calories": 350}
    }

    print(f"{Fore.MAGENTA}{Style.BRIGHT}Завдання 6: Жадібні алгоритми та динамічне програмування{Style.RESET_ALL}")
    print(f"{Fore.MAGENTA}" + "=" * 60 + f"{Style.RESET_ALL}")
    print()

    analyze_efficiency(items)

    budgets = [50, 100, 150]

    for budget in budgets:
        compare_algorithms(items, budget)
        print(f"{Fore.MAGENTA}" + "=" * 60 + f"{Style.RESET_ALL}")

    test_edge_cases(items)

    print(f"{Fore.GREEN}{Style.BRIGHT}Висновки:{Style.RESET_ALL}")
    print(f"{Fore.GREEN}" + "-" * 20 + f"{Style.RESET_ALL}")
    print(f"{Fore.CYAN}• Жадібний алгоритм:{Style.RESET_ALL} швидший {Fore.YELLOW}O(n log n){Style.RESET_ALL}, але не завжди оптимальний")
    print(f"{Fore.CYAN}• Динамічне програмування:{Style.RESET_ALL} повільніший {Fore.YELLOW}O(n×budget){Style.RESET_ALL}, але гарантує оптимум")
    print(f"{Fore.CYAN}• Для малих бюджетів{Style.RESET_ALL} результати часто збігаються")
    print(f"{Fore.CYAN}• При збільшенні бюджету{Style.RESET_ALL} {Fore.BLUE}DP{Style.RESET_ALL} показує свою перевагу")
    print(f"{Fore.CYAN}• Обидва алгоритми{Style.RESET_ALL} коректно обробляють крайні випадки")
