import random
import matplotlib.pyplot as plt


def monte_carlo_dice_simulation(num_simulations):
    """
    Симулює кидання двох кубиків методом Монте-Карло

    Args:
        num_simulations: кількість симуляцій

    Returns:
        dict: словник з сумами та їх частотами
    """
    sum_counts = {i: 0 for i in range(2, 13)}

    for _ in range(num_simulations):
        dice1 = random.randint(1, 6)
        dice2 = random.randint(1, 6)
        dice_sum = dice1 + dice2
        sum_counts[dice_sum] += 1

    return sum_counts


def calculate_probabilities(sum_counts, total_simulations):
    """
    Обчислює ймовірності на основі частот

    Args:
        sum_counts: словник з частотами
        total_simulations: загальна кількість симуляцій

    Returns:
        dict: словник з ймовірностями у відсотках
    """
    probabilities = {}
    for dice_sum, count in sum_counts.items():
        probabilities[dice_sum] = (count / total_simulations) * 100

    return probabilities


def get_theoretical_probabilities():
    """
    Повертає теоретичні ймовірності для сум двох кубиків
    """
    theoretical = {
        2: 2.78, 3: 5.56, 4: 8.33, 5: 11.11, 6: 13.89,
        7: 16.67, 8: 13.89, 9: 11.11, 10: 8.33, 11: 5.56, 12: 2.78
    }
    return theoretical


def compare_results(monte_carlo_probs, theoretical_probs):
    """
    Порівнює результати Монте-Карло з теоретичними значеннями
    """
    print(f"{'Сума':<4} {'Монте-Карло':<12} {'Теоретична':<12} {'Різниця':<10}")
    print("-" * 50)

    total_error = 0
    for dice_sum in range(2, 13):
        mc_prob = monte_carlo_probs[dice_sum]
        theo_prob = theoretical_probs[dice_sum]
        difference = abs(mc_prob - theo_prob)
        total_error += difference

        print(f"{dice_sum:<4} {mc_prob:<12.2f}% {theo_prob:<12.2f}% {difference:<10.2f}%")

    print(f"\nСередня абсолютна похибка: {total_error / 11:.2f}%")


def plot_comparison(monte_carlo_probs, theoretical_probs):
    """
    Створює графік порівняння результатів
    """
    sums = list(range(2, 13))
    mc_values = [monte_carlo_probs[s] for s in sums]
    theo_values = [theoretical_probs[s] for s in sums]

    plt.figure(figsize=(12, 6))

    x = range(len(sums))
    width = 0.35

    plt.bar([i - width/2 for i in x], mc_values, width,
            label='Монте-Карло', alpha=0.8)
    plt.bar([i + width/2 for i in x], theo_values, width,
            label='Теоретичні значення', alpha=0.8)

    plt.xlabel('Сума кубиків')
    plt.ylabel('Ймовірність (%)')
    plt.title('Порівняння результатів Монте-Карло з теоретичними значеннями')
    plt.xticks(x, sums)
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.show()


def analyze_convergence():
    """
    Аналізує збіжність методу при збільшенні кількості симуляцій
    """
    simulation_counts = [1000, 10000, 100000, 1000000]
    theoretical_prob_7 = 16.67  # Ймовірність для суми 7

    print("\nАналіз збіжності для суми 7:")
    print(f"{'Симуляції':<10} {'Результат':<10} {'Похибка':<10}")
    print("-" * 35)

    for num_sims in simulation_counts:
        counts = monte_carlo_dice_simulation(num_sims)
        prob_7 = (counts[7] / num_sims) * 100
        error = abs(prob_7 - theoretical_prob_7)

        print(f"{num_sims:<10,} {prob_7:<10.2f}% {error:<10.2f}%")


def detailed_analysis():
    """
    Детальний аналіз розподілу результатів
    """
    num_runs = 10
    num_simulations = 100000

    results_for_7 = []

    for _ in range(num_runs):
        counts = monte_carlo_dice_simulation(num_simulations)
        prob_7 = (counts[7] / num_simulations) * 100
        results_for_7.append(prob_7)

    mean_prob = sum(results_for_7) / len(results_for_7)
    variance = sum((x - mean_prob)**2 for x in results_for_7) / len(results_for_7)
    std_dev = variance ** 0.5

    print(f"\nСтатистичний аналіз для суми 7 ({num_runs} запусків):")
    print(f"Середнє значення: {mean_prob:.2f}%")
    print(f"Стандартне відхилення: {std_dev:.2f}%")
    print(f"Теоретичне значення: 16.67%")


def main():
    """
    Основна функція для запуску симуляції
    """
    num_simulations = 1000000  # Мільйон симуляцій для точності

    print(f"Запуск симуляції з {num_simulations:,} кидками...")

    # Симуляція Монте-Карло
    sum_counts = monte_carlo_dice_simulation(num_simulations)
    monte_carlo_probs = calculate_probabilities(sum_counts, num_simulations)

    # Теоретичні ймовірності
    theoretical_probs = get_theoretical_probabilities()

    # Порівняння та виведення результатів
    compare_results(monte_carlo_probs, theoretical_probs)

    # Візуалізація
    plot_comparison(monte_carlo_probs, theoretical_probs)

    # Аналіз збіжності
    analyze_convergence()


if __name__ == "__main__":
    main()

    # Додаткові аналізи
    detailed_analysis()