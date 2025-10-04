import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import argparse
import sys
from colorama import init, Fore, Style
from typing import Tuple

init()


def setup_command_line_parser():
    parser = argparse.ArgumentParser(
        description="Генерація фракталу 'Дерево Піфагора'",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Приклади використання:
  python task_02_1.py                    # рівень 6, розмір 80
  python task_02_1.py --level 8          # рівень 8, розмір 80
  python task_02_1.py --level 5 --size 100  # рівень 5, розмір 100

Рекомендації:
  - Рівень 0-4: швидкий результат, проста структура
  - Рівень 5-8: гарний баланс деталей та швидкості (як на зображенні)
  - Рівень 9+: дуже детально, може бути повільно
        """
    )

    parser.add_argument(
        "--level", "-l",
        type=int,
        default=8,
        help="Рівень рекурсії (глибина деталізації дерева, за замовчуванням: 8)"
    )

    parser.add_argument(
        "--size", "-s",
        type=int,
        default=80,
        help="Розмір сторони початкового квадрата (за замовчуванням: 80)"
    )

    return parser.parse_args()


def validate_input_parameters(recursion_level: int, square_size: int) -> None:
    """Валідація вхідних параметрів"""
    if recursion_level < 0:
        raise ValueError("Рівень рекурсії не може бути від'ємним")

    if recursion_level > 12:
        print(f"{Fore.YELLOW}Попередження: високий рівень може бути дуже повільним{Style.RESET_ALL}")

    if square_size <= 0:
        raise ValueError("Розмір квадрата повинен бути позитивним числом")

    if square_size > 200:
        print(f"{Fore.YELLOW}Попередження: великий розмір може не поміститися{Style.RESET_ALL}")


def draw_square(ax, bottom_left_x: float, bottom_left_y: float, size: float, angle: float) -> Tuple[float, float, float, float]:
    """
    Малює квадрат і повертає координати верхніх кутів

    Args:
        ax: matplotlib axes
        bottom_left_x, bottom_left_y: координати лівого нижнього кута
        size: розмір сторони квадрата
        angle: кут повороту в радіанах

    Returns:
        Координати верхніх кутів (top_left_x, top_left_y, top_right_x, top_right_y)
    """
    cos_a = np.cos(angle)
    sin_a = np.sin(angle)

    corners = [
        (0, 0),           # bottom_left
        (size, 0),        # bottom_right
        (size, size),     # top_right
        (0, size)         # top_left
    ]

    rotated_corners = []
    for x, y in corners:
        new_x = bottom_left_x + x * cos_a - y * sin_a
        new_y = bottom_left_y + x * sin_a + y * cos_a
        rotated_corners.append((new_x, new_y))

    square = patches.Polygon(rotated_corners,
                           facecolor='lightblue',
                           edgecolor='black',
                           linewidth=0.5,
                           alpha=0.8)
    ax.add_patch(square)

    top_left = rotated_corners[3]
    top_right = rotated_corners[2]

    return top_left[0], top_left[1], top_right[0], top_right[1]


def pythagoras_tree(ax, bottom_left_x: float, bottom_left_y: float, size: float, angle: float, level: int) -> None:
    """
    Рекурсивно генерує дерево Піфагора точно як на зображенні

    Args:
        ax: matplotlib axes для малювання
        bottom_left_x, bottom_left_y: координати лівого нижнього кута квадрата
        size: розмір сторони квадрата
        angle: кут повороту квадрата
        level: поточний рівень рекурсії (0 = базовий випадок)
    """
    if level <= 0:
        return

    top_left_x, top_left_y, top_right_x, top_right_y = draw_square(ax, bottom_left_x, bottom_left_y, size, angle)

    # Для дерева Піфагора використовуємо прямокутний трикутник
    # з кутами 45° та 45° (рівнобедрений прямокутний трикутник)

    left_size = size * np.cos(np.pi / 4)
    right_size = size * np.sin(np.pi / 4)

    left_angle = angle + np.pi / 4
    right_angle = angle - np.pi / 4

    left_x = top_left_x
    left_y = top_left_y

    right_offset_x = -right_size * np.cos(right_angle)
    right_offset_y = -right_size * np.sin(right_angle)
    right_x = top_right_x + right_offset_x
    right_y = top_right_y + right_offset_y

    pythagoras_tree(ax, left_x, left_y, left_size, left_angle, level - 1)
    pythagoras_tree(ax, right_x, right_y, right_size, right_angle, level - 1)


def setup_matplotlib_environment(window_title: str, size: int, level: int) -> Tuple[plt.Figure, plt.Axes]:
    """Налаштування середовища matplotlib для візуалізації"""
    plt.style.use('default')
    fig, ax = plt.subplots(figsize=(10, 8))

    fig.patch.set_facecolor('white')
    ax.set_facecolor('white')

    margin_factor = 1.5 + level * 0.2
    margin = size * margin_factor

    center_x = 0
    center_y = 0

    ax.set_xlim(center_x - margin, center_x + margin)
    ax.set_ylim(center_y - margin/2, center_y + margin * 2  )

    ax.set_aspect('equal')
    ax.axis('off')

    plt.title(window_title, color='darkblue', fontsize=18, pad=20)

    return fig, ax


def display_fractal_info(recursion_level: int, square_size: int) -> None:
    """Виводить інформацію про параметри фракталу"""
    total_squares = sum(2**i for i in range(recursion_level + 1))

    print("\n" + "="*60)
    print(f"{Fore.MAGENTA}{Style.BRIGHT}ДЕРЕВО ПІФАГОРА{Style.RESET_ALL}")
    print("="*60)
    print(f"{Fore.CYAN}Рівень рекурсії:{Style.RESET_ALL} {recursion_level}")
    print(f"{Fore.CYAN}Розмір початкового квадрата:{Style.RESET_ALL} {square_size} пікселів")
    print(f"{Fore.CYAN}Загальна кількість квадратів:{Style.RESET_ALL} {total_squares:,}")

    if recursion_level == 0:
        print(f"{Fore.GREEN}Корінь дерева{Style.RESET_ALL}")
    elif recursion_level <= 3:
        print(f"{Fore.GREEN}Молоде дерево{Style.RESET_ALL}")
    elif recursion_level <= 6:
        print(f"{Fore.YELLOW}Гарно розвинене дерево (як на зображенні){Style.RESET_ALL}")
    elif recursion_level <= 9:
        print(f"{Fore.YELLOW}Дуже деталізоване дерево{Style.RESET_ALL}")
    else:
        print(f"{Fore.RED}Надзвичайно складне дерево (може бути повільно){Style.RESET_ALL}")

    print("="*60)


def main():
    """Головна функція програми"""
    try:
        args = setup_command_line_parser()
        recursion_level = args.level
        square_size = args.size

        validate_input_parameters(recursion_level, square_size)
        display_fractal_info(recursion_level, square_size)

        print(f"\n{Fore.CYAN}Генерую дерево Піфагора...{Style.RESET_ALL}")

        window_title = f"Дерево Піфагора - Рівень {recursion_level}"
        fig, ax = setup_matplotlib_environment(window_title, square_size, recursion_level)

        # Стартова позиція - центруємо перший квадрат вгорі
        start_x = -square_size / 2
        start_y = square_size * 0.5  # Позиціонуємо в верхній частині
        start_angle = 0  # Початковий кут (квадрат стоїть прямо)

        # Генеруємо класичне дерево Піфагора
        pythagoras_tree(ax, start_x, start_y, square_size, start_angle, recursion_level)

        print(f"\n{Fore.GREEN}Готово! Дерево Піфагора згенеровано.{Style.RESET_ALL}")
        print(f"{Fore.WHITE}Закрийте вікно для завершення програми{Style.RESET_ALL}")

        plt.tight_layout()
        plt.show()

    except KeyboardInterrupt:
        print(f"\n{Fore.YELLOW}Генерацію перервано{Style.RESET_ALL}")
        sys.exit(0)
    except ValueError as error:
        print(f"\n{Fore.RED}Помилка: {error}{Style.RESET_ALL}")
        sys.exit(1)
    except Exception as error:
        print(f"\n{Fore.RED}Неочікувана помилка: {error}{Style.RESET_ALL}")
        sys.exit(1)


if __name__ == "__main__":
    main()
