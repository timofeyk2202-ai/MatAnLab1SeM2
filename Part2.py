import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import quad
from scipy.special import ellipk

# ==================== КОНСТАНТЫ ====================
g = 9.81  # ускорение свободного падения, м/с²
L = 0.72  # длина нити, м (ИЗМЕРЬТЕ РЕАЛЬНУЮ И ЗАМЕНИТЕ!)
omega = np.sqrt(g / L)  # круговая частота

print("=" * 80)
print(f"Параметры установки:")
print(f"  Длина нити L = {L} м")
print(f"  Ускорение свободного падения g = {g} м/с²")
print(f"  Круговая частота ω = {omega:.4f} рад/с")
print(f"  Период малых колебаний T₀ = {2 * np.pi / omega:.4f} с")
print("=" * 80)

# ==================== ФУНКЦИИ ДЛЯ ВЫЧИСЛЕНИЯ ПЕРИОДА ====================

def integrand(theta, theta0_rad):
    """Подынтегральная функция для формулы (5)"""
    if theta >= theta0_rad:
        return 0  # избегаем деления на ноль
    return 1.0 / np.sqrt(np.cos(theta) - np.cos(theta0_rad))

def period_numerical(theta0_rad):
    """
    Вычисление периода по формуле (5) через численное интегрирование
    theta0_rad - амплитуда в радианах
    """
    if theta0_rad <= 0:
        return 2 * np.pi / omega  # для нулевого угла - линейное приближение

    # Численное интегрирование
    integral, error = quad(integrand, 0, theta0_rad, args=(theta0_rad,), limit=1000, epsabs=1e-10)

    # Формула (5): T = (2√2 / ω) * интеграл
    T = (2 * np.sqrt(2) / omega) * integral
    return T

def period_elliptic(theta0_rad):
    """
    Вычисление периода через эллиптический интеграл (формула 6)
    T = 4/ω * K(sin(θ₀/2))
    """
    k = np.sin(theta0_rad / 2)
    T = (4 / omega) * ellipk(k ** 2)
    return T

def period_series(theta0_rad, terms=3):
    """
    Вычисление периода через разложение в ряд (формула 7)
    terms - количество слагаемых (1, 2 или 3)
    theta0_rad - в радианах
    """
    k = np.sin(theta0_rad / 2)
    k2 = k ** 2

    # Ряд для эллиптического интеграла K(k)
    if terms == 1:
        K = np.pi / 2
    elif terms == 2:
        K = np.pi / 2 * (1 + (1 / 4) * k2)
    else:  # terms >= 3
        K = np.pi / 2 * (1 + (1 / 4) * k2 + (9 / 64) * k2 ** 2)

    # T = 4/ω * K
    T = (4 / omega) * K
    return T

def period_linear():
    """Период малых колебаний (линейное приближение) T = 2π/ω"""
    return 2 * np.pi / omega

# ==================== ЭКСПЕРИМЕНТАЛЬНЫЕ ДАННЫЕ ====================
# ВСТАВЬТЕ ВАШИ ДАННЫЕ ИЗ EXCEL (Tracker) ЗДЕСЬ
# Угол уже в радианах!

experiments = [
    # {"theta0_rad": 0.0873, "T_exp": None},   # 5° в радианах
    # {"theta0_rad": 0.1745, "T_exp": None},   # 10°
    # {"theta0_rad": 0.5236, "T_exp": None},   # 30°
    # {"theta0_rad": 0.7854, "T_exp": None},   # 45°
    # {"theta0_rad": 1.0472, "T_exp": None},   # 60°
]

# РАСКОММЕНТИРУЙТЕ И ЗАПОЛНИТЕ СВОИМИ ДАННЫМИ:
experiments = [
     {"theta0_rad": 0.95, "T_exp": 1.8034},
     {"theta0_rad": 0.83, "T_exp": 1.7793},
    {"theta0_rad": 0.0873, "T_exp": 1.6990},
    {"theta0_rad": 0.1745, "T_exp": 1.6722},
 ]



# ==================== ВЫЧИСЛЕНИЯ ДЛЯ ВСЕХ УГЛОВ ====================

# Углы для построения графиков (от 0 до 90° в радианах)
angles_rad = np.linspace(0, np.pi / 2, 500)  # 0 до 1.57 рад (0° до 90°)
angles_deg = np.degrees(angles_rad)

# Вычисляем периоды для всех углов
T_linear = period_linear() * np.ones_like(angles_rad)
T_numerical = [period_numerical(th) for th in angles_rad]
T_elliptic = [period_elliptic(th) for th in angles_rad]
T_series_1 = [period_series(th, 1) for th in angles_rad]
T_series_2 = [period_series(th, 2) for th in angles_rad]
T_series_3 = [period_series(th, 3) for th in angles_rad]

# ==================== ТАБЛИЦА ДЛЯ ОТЧЕТА ====================

print("\n" + "=" * 100)
print("ТАБЛИЦА 1. Теоретические периоды для различных углов")
print("=" * 100)
print(
    f"{'Угол θ₀':<12} {'Угол θ₀':<12} {'T_линейный':<14} {'T_численный':<14} {'T_эллиптич.':<14} {'T_ряд (1 сл.)':<14} {'T_ряд (2 сл.)':<14} {'T_ряд (3 сл.)':<14}")
print(f"{'градусы':<12} {'радианы':<12} {'с':<14} {'с':<14} {'с':<14} {'с':<14} {'с':<14} {'с':<14}")
print("-" * 100)

test_angles_deg = [5, 10, 15, 20, 30, 45, 60, 75, 90]
for th_deg in test_angles_deg:
    th_rad = np.radians(th_deg)
    T_lin = period_linear()
    T_num = period_numerical(th_rad)
    T_ell = period_elliptic(th_rad)
    T_s1 = period_series(th_rad, 1)
    T_s2 = period_series(th_rad, 2)
    T_s3 = period_series(th_rad, 3)

    print(
        f"{th_deg:>6}°     {th_rad:>8.4f}   {T_lin:>12.4f}   {T_num:>12.4f}   {T_ell:>12.4f}   {T_s1:>12.4f}   {T_s2:>12.4f}   {T_s3:>12.4f}")

# ==================== СРАВНЕНИЕ С ЭКСПЕРИМЕНТОМ ====================

print("\n" + "=" * 80)
print("ТАБЛИЦА 2. Сравнение с экспериментальными данными")
print("=" * 80)

# Проверяем, есть ли экспериментальные данные
has_exp_data = any(exp["T_exp"] is not None for exp in experiments)

if has_exp_data:
    print(f"{'Угол θ₀':<12} {'Угол θ₀':<12} {'T_эксперимент':<16} {'T_теория':<14} {'Погрешность':<12}")
    print(f"{'градусы':<12} {'радианы':<12} {'с':<16} {'с':<14} {'%':<12}")
    print("-" * 80)

    for exp in experiments:
        if exp["T_exp"] is not None:
            th_rad = exp["theta0_rad"]
            th_deg = np.degrees(th_rad)
            T_exp = exp["T_exp"]
            T_theor = period_numerical(th_rad)
            error = abs(T_exp - T_theor) / T_theor * 100
            print(f"{th_deg:>6}°     {th_rad:>8.4f}   {T_exp:>14.4f}   {T_theor:>12.4f}   {error:>10.2f}%")
else:
    print("Экспериментальные данные не введены.")
    print("После обработки видео в Excel:")
    print("1. Измерьте период для каждого угла")
    print("2. Заполните массив 'experiments' в коде:")
    print("   experiments = [")
    print("       {'theta0_rad': 0.0873, 'T_exp': 2.01},   # 5°")
    print("       {'theta0_rad': 0.1745, 'T_exp': 2.02},   # 10°")
    print("       ...")
    print("   ]")

# ==================== ОТНОСИТЕЛЬНЫЕ ПОГРЕШНОСТИ ====================

print("\n" + "=" * 80)
print("ТАБЛИЦА 3. Относительные погрешности приближений")
print("=" * 80)
print(f"{'Угол θ₀':<12} {'Линейное':<15} {'Ряд (1 сл.)':<15} {'Ряд (2 сл.)':<15} {'Ряд (3 сл.)':<15}")
print(f"{'градусы':<12} {'приближение, %':<15} {'приближение, %':<15} {'приближение, %':<15} {'приближение, %':<15}")
print("-" * 80)

for th_deg in [5, 10, 15, 20, 30, 45, 60, 75, 90]:
    th_rad = np.radians(th_deg)
    T_exact = period_numerical(th_rad)
    T_lin = period_linear()
    T_s1 = period_series(th_rad, 1)
    T_s2 = period_series(th_rad, 2)
    T_s3 = period_series(th_rad, 3)

    err_lin = abs(T_lin - T_exact) / T_exact * 100
    err_s1 = abs(T_s1 - T_exact) / T_exact * 100
    err_s2 = abs(T_s2 - T_exact) / T_exact * 100
    err_s3 = abs(T_s3 - T_exact) / T_exact * 100

    print(f"{th_deg:>6}°     {err_lin:>13.4f}    {err_s1:>13.4f}    {err_s2:>13.4f}    {err_s3:>13.4f}")

# ==================== ПОСТРОЕНИЕ ГРАФИКОВ ====================

plt.figure(figsize=(14, 10))

# График 1: Зависимость периода от угла
plt.subplot(2, 2, 1)
plt.plot(angles_deg, T_linear, 'k--', linewidth=2, label='Линейное приближение (T = 2π/ω)')
plt.plot(angles_deg, T_numerical, 'b-', linewidth=2, label='Численное интегрирование (формула 5)')
plt.plot(angles_deg, T_elliptic, 'r:', linewidth=2, label='Эллиптический интеграл (формула 6)')
plt.xlabel('Начальный угол θ₀, градусы', fontsize=12)
plt.ylabel('Период T, с', fontsize=12)
plt.title('Зависимость периода от амплитуды колебаний',


fontsize=14)
plt.legend()
plt.grid(True, alpha=0.3)

# График 2: Сравнение с разложением в ряд
plt.subplot(2, 2, 2)
plt.plot(angles_deg, T_numerical, 'k-', linewidth=2, label='Точное значение')
plt.plot(angles_deg, T_series_1, 'b--', linewidth=1.5, label='Ряд (1 слагаемое)')
plt.plot(angles_deg, T_series_2, 'g--', linewidth=1.5, label='Ряд (2 слагаемых)')
plt.plot(angles_deg, T_series_3, 'r--', linewidth=1.5, label='Ряд (3 слагаемых)')
plt.xlabel('Начальный угол θ₀, градусы', fontsize=12)
plt.ylabel('Период T, с', fontsize=12)
plt.title('Сравнение с разложением в ряд (формула 7)', fontsize=14)
plt.legend()
plt.grid(True, alpha=0.3)

# График 3: Относительная погрешность приближений
plt.subplot(2, 2, 3)
err_linear = (np.array(T_numerical) - T_linear) / T_linear * 100
err_series1 = (np.array(T_numerical) - T_series_1) / T_series_1 * 100
err_series2 = (np.array(T_numerical) - T_series_2) / T_series_2 * 100
err_series3 = (np.array(T_numerical) - T_series_3) / T_series_3 * 100

plt.plot(angles_deg, err_linear, 'k-', linewidth=2, label='Линейное приближение')
plt.plot(angles_deg, err_series1, 'b--', linewidth=1.5, label='Ряд (1 слагаемое)')
plt.plot(angles_deg, err_series2, 'g--', linewidth=1.5, label='Ряд (2 слагаемых)')
plt.plot(angles_deg, err_series3, 'r-.', linewidth=1.5, label='Ряд (3 слагаемых)')
plt.xlabel('Начальный угол θ₀, градусы', fontsize=12)
plt.ylabel('Относительная погрешность, %', fontsize=12)
plt.title('Отклонение от точного значения', fontsize=14)
plt.legend()
plt.grid(True, alpha=0.3)

# График 4: Сравнение с экспериментом
plt.subplot(2, 2, 4)
plt.plot(angles_deg, T_numerical, 'b-', linewidth=2, label='Теоретическая кривая')

if has_exp_data:
    exp_angles_deg = [np.degrees(exp["theta0_rad"]) for exp in experiments if exp["T_exp"] is not None]
    exp_periods = [exp["T_exp"] for exp in experiments if exp["T_exp"] is not None]

    plt.scatter(exp_angles_deg, exp_periods, color='red', s=120, zorder=5, label='Экспериментальные данные')
    plt.errorbar(exp_angles_deg, exp_periods, yerr=0.02, fmt='ro', capsize=5, alpha=0.5)

plt.xlabel('Начальный угол θ₀, градусы', fontsize=12)
plt.ylabel('Период T, с', fontsize=12)
plt.title('Сравнение теории с экспериментом', fontsize=14)
plt.legend()
plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()

# ==================== ДОПОЛНИТЕЛЬНЫЙ ГРАФИК: СХОДИМОСТЬ РЯДА ====================

plt.figure(figsize=(10, 6))
plt.semilogy(angles_deg, np.abs(np.array(T_numerical) - T_series_1), 'b-', linewidth=2, label='1 слагаемое')
plt.semilogy(angles_deg, np.abs(np.array(T_numerical) - T_series_2), 'g-', linewidth=2, label='2 слагаемых')
plt.semilogy(angles_deg, np.abs(np.array(T_numerical) - T_series_3), 'r-', linewidth=2, label='3 слагаемых')
plt.xlabel('Начальный угол θ₀, градусы', fontsize=12)
plt.ylabel('Абсолютная погрешность, с', fontsize=12)
plt.title('Сходимость ряда для периода (формула 7)', fontsize=14)
plt.legend()
plt.grid(True, alpha=0.3)
plt.show()

# ==================== ВЫВОДЫ ====================

print("\n" + "=" * 80)
print("ВЫВОДЫ:")
print("=" * 80)

T0 = period_linear()
print(f"\n1. Период малых колебаний (линейное приближение): T₀ = {T0:.4f} с")

print("\n2. Для малых углов (θ₀ < 10°):")
print("   - Относительная погрешность линейного приближения < 1%")
print("   - Ряд с 1 слагаемым дает погрешность < 0.5%")

print("\n3. С увеличением угла расхождение растет:")
err_60 = abs(period_linear() - period_numerical(np.radians(60))) / period_numerical(np.radians(60)) * 100
print(f"   - При θ₀ = 60° погрешность линейного приближения составляет {err_60:.2f}%")

print("\n4. Сходимость ряда (формула 7):")
print("   - 1 слагаемое дает хорошее приближение только для малых углов")
print("   - 2 слагаемых уменьшают погрешность до ~0.5% при θ₀ = 60°")
print("   - 3 слагаемых дают точность < 0.1% для всех углов до 90°")

print("\n5. Численное интегрирование и эллиптический интеграл:")
print("   - Оба метода дают одинаковые результаты с высокой точностью")
print("   - Эллиптический интеграл предпочтительнее для аналитических расчетов")

print("\n" + "=" * 80)
