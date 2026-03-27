import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle

# ==================== НАСТРОЙКИ ====================
a, b = 0, 2  # отрезок интегрирования

def f(x): return x ** 3  # функция

def F(x): return x ** 4 / 4  # первообразная (для проверки)

exact_integral = F(b) - F(a)  # точное значение = 4
print(f"Точное значение интеграла: {exact_integral}\n")

# ==================== ФУНКЦИИ ДЛЯ ВЫЧИСЛЕНИЯ ====================

def left_rectangles(f, a, b, n):
    """Левые прямоугольники"""
    x = np.linspace(a, b, n + 1)
    dx = (b - a) / n
    return np.sum(f(x[:-1])) * dx

def right_rectangles(f, a, b, n):
    """Правые прямоугольники"""
    x = np.linspace(a, b, n + 1)
    dx = (b - a) / n
    return np.sum(f(x[1:])) * dx

def midpoint_rectangles(f, a, b, n):
    """Средние прямоугольники"""
    x = np.linspace(a, b, n + 1)
    dx = (b - a) / n
    x_mid = (x[:-1] + x[1:]) / 2
    return np.sum(f(x_mid)) * dx

def trapezoidal(f, a, b, n):
    """Формула трапеций"""
    x = np.linspace(a, b, n + 1)
    dx = (b - a) / n
    return (f(a) + 2 * np.sum(f(x[1:-1])) + f(b)) * dx / 2

# ==================== ВЫЧИСЛЕНИЕ ДЛЯ РАЗНЫХ n ====================

n_values = [5, 10, 20, 50, 100]
methods = {
    "Левые прямоугольники": left_rectangles,
    "Правые прямоугольники": right_rectangles,
    "Средние прямоугольники": midpoint_rectangles,
    "Трапеции": trapezoidal
}

print("=" * 70)
print(f"{'Метод':<25} {'n=5':<12} {'n=10':<12} {'n=20':<12} {'n=50':<12} {'n=100':<12}")
print("-" * 70)

results = {name: [] for name in methods}

for name, method in methods.items():
    print(f"{name:<25}", end=" ")
    for n in n_values:
        approx = method(f, a, b, n)
        results[name].append(approx)
        print(f"{approx:.6f}", end="   ")
    print()

# ==================== ПОГРЕШНОСТИ ====================

print("\n" + "=" * 70)
print("Абсолютные погрешности |I_точн - I_прибл|:")
print("-" * 70)
print(f"{'Метод':<25}", end=" ")
for n in n_values:
    print(f"n={n:<8}", end=" ")
print()

for name in methods:
    print(f"{name:<25}", end=" ")
    for i, n in enumerate(n_values):
        err = abs(exact_integral - results[name][i])
        print(f"{err:.6e}", end="   ")
    print()

# ==================== ТЕОРЕТИЧЕСКАЯ ПОГРЕШНОСТЬ ====================

print("\n" + "=" * 70)
print("Теоретические оценки погрешности:")
print("-" * 70)

# Для f(x) = x^3 на [0,2]:
# f'(x) = 3x^2, max|f'| = 12
# f''(x) = 6x, max|f''| = 12

max_f1 = 12.0  # max |f'|
max_f2 = 12.0  # max |f''|

print(f"max |f'(x)| = {max_f1},  max |f''(x)| = {max_f2}")
print()

for n in n_values:
    print(f"n = {n}:")
    print(f"  Левые/правые прямоугольники: |R| ≤ {max_f1 * (b - a) ** 2 / (2 * n):.6f}")
    print(f"  Средние прямоугольники:      |R| ≤ {max_f2 * (b - a) ** 3 / (24 * n ** 2):.6f}")
    print(f"  Трапеции:                    |R| ≤ {max_f2 * (b - a) ** 3 / (12 * n ** 2):.6f}")
    print()

# ==================== ПОСТРОЕНИЕ ГРАФИКОВ ====================

def plot_integral_sum(method_name, n):
    """Построение графика функции и интегральной суммы"""
    fig, ax = plt.subplots(figsize=(10, 6))

    # Тонкая сетка для гладкого графика функции
    x_smooth = np.linspace(a, b, 500)
    y_smooth = f(x_smooth)
    ax.plot(x_smooth, y_smooth, 'b-', linewidth=2, label=f'f(x) = x³')

    # Точки разбиения
    x_nodes = np.linspace(a, b, n + 1)
    dx = (b - a) / n

    if method_name == "Левые прямоугольники":
        x_rect = x_nodes[:-1]
        for x0 in x_rect:
            rect = Rectangle((x0, 0), dx, f(x0),
                             facecolor='lightgreen', edgecolor='green', alpha=0.7)
            ax.add_patch(rect)
        label = f"Левые прямоугольники, n={n}"

    elif method_name == "Правые прямоугольники":
        x_rect = x_nodes[1:]
        for x0 in x_rect:
            rect = Rectangle((x0 - dx, 0), dx, f(x0),
                             facecolor='lightcoral',


edgecolor='red', alpha=0.7)
            ax.add_patch(rect)
        label = f"Правые прямоугольники, n={n}"

    elif method_name == "Средние прямоугольники":
        x_mid = (x_nodes[:-1] + x_nodes[1:]) / 2
        for i, x0 in enumerate(x_nodes[:-1]):
            rect = Rectangle((x0, 0), dx, f(x_mid[i]),
                             facecolor='lightblue', edgecolor='blue', alpha=0.7)
            ax.add_patch(rect)
        label = f"Средние прямоугольники, n={n}"

    elif method_name == "Трапеции":
        for i in range(n):
            x_trap = [x_nodes[i], x_nodes[i], x_nodes[i + 1], x_nodes[i + 1]]
            y_trap = [0, f(x_nodes[i]), f(x_nodes[i + 1]), 0]
            poly = Polygon(np.column_stack([x_trap, y_trap]),
                           facecolor='gold', edgecolor='orange', alpha=0.7)
            ax.add_patch(poly)
        label = f"Трапеции, n={n}"

    # Оформление графика
    ax.set_xlabel('x', fontsize=12)
    ax.set_ylabel('f(x)', fontsize=12)
    ax.set_title(label, fontsize=14)
    ax.legend()
    ax.grid(True, alpha=0.3)
    ax.set_xlim(a, b)
    ax.set_ylim(0, max(f(b), max(f(x_smooth))) * 1.1)

    # Вычисленное значение
    if method_name == "Левые прямоугольники":
        value = left_rectangles(f, a, b, n)
    elif method_name == "Правые прямоугольники":
        value = right_rectangles(f, a, b, n)
    elif method_name == "Средние прямоугольники":
        value = midpoint_rectangles(f, a, b, n)
    else:
        value = trapezoidal(f, a, b, n)

    ax.text(0.05, 0.95,
            f"Интегральная сумма = {value:.6f}\nТочное значение = {exact_integral}\nПогрешность = {abs(exact_integral - value):.6e}",
            transform=ax.transAxes, fontsize=10,
            verticalalignment='top', bbox=dict(boxstyle='round', facecolor='white', alpha=0.8))

    plt.tight_layout()
    return fig

# ==================== ПОСТРОЕНИЕ ГРАФИКОВ ДЛЯ ОТЧЕТА ====================

# Для n = 10 и n = 100 для каждого метода
methods_to_plot = ["Левые прямоугольники", "Правые прямоугольники",
                   "Средние прямоугольники", "Трапеции"]
n_to_plot = [10, 100]

for method in methods_to_plot:
    for n in n_to_plot:
        fig = plot_integral_sum(method, n)
        plt.show()

# ==================== ДОПОЛНИТЕЛЬНО: СРАВНЕНИЕ ПОГРЕШНОСТЕЙ ====================

plt.figure(figsize=(10, 6))
for name in methods:
    errors = [abs(exact_integral - results[name][i]) for i in range(len(n_values))]
    plt.loglog(n_values, errors, 'o-', label=name, linewidth=2)

# Теоретические оценки
n_theor = np.array([5, 10, 20, 50, 100])
plt.loglog(n_theor, 24 / n_theor, 'k--', linewidth=1.5, label='Теор. (прямоугольники) ~ 24/n')
plt.loglog(n_theor, 4 / n_theor ** 2, 'k:', linewidth=1.5, label='Теор. (средние) ~ 4/n²')
plt.loglog(n_theor, 8 / n_theor ** 2, 'k-.', linewidth=1.5, label='Теор. (трапеции) ~ 8/n²')

plt.xlabel('n (число разбиений)', fontsize=12)
plt.ylabel('Абсолютная погрешность', fontsize=12)
plt.title('Сравнение погрешностей методов численного интегрирования', fontsize=14)
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()

# ==================== ВЫВОД В ТАБЛИЧНОМ ВИДЕ ====================

print("\n" + "=" * 70)
print("Сводная таблица результатов:")
print("=" * 70)
print(f"{'n':<6} {'Метод':<25} {'Приближение':<15} {'Погрешность':<15} {'Теор. оценка':<15}")
print("-" * 70)

for n in n_values:
    for name in methods:
        approx = results[name][n_values.index(n)]
        error = abs(exact_integral - approx)

        if name in ["Левые прямоугольники", "Правые прямоугольники"]:
            teor = max_f1 * (b - a) ** 2 / (2 * n)
        elif name == "Средние прямоугольники":
            teor = max_f2 * (b - a) ** 3 / (24 * n ** 2)
        else:  # трапеции
            teor = max_f2 * (b - a) ** 3 / (12 * n ** 2)

        print(f"{n:<6} {name:<25} {approx:<15.6f} {error:<15.6e} {teor:<15.6f}")
    print("-" * 70)
plt.show
plt.show

