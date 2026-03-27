# =============================================================================
# Вычисление периода математического маятника методом трапеций
# =============================================================================

import numpy as np
from scipy.special import ellipk

# ==================== ПАРАМЕТРЫ ====================
g = 9.81  # ускорение свободного падения, м/с²
L = 0.72  # длина нити, м
omega = np.sqrt(g / L)


# ==================== ПОДЫНТЕГРАЛЬНАЯ ФУНКЦИЯ ====================

def integrand(theta, theta0):
    """f(θ) = 1 / √(cos θ - cos θ₀)"""
    if theta >= theta0:
        return 0.0
    denom = np.cos(theta) - np.cos(theta0)
    return 1.0 / np.sqrt(denom) if denom > 0 else 0.0


# ==================== МЕТОД ТРАПЕЦИЙ ====================

def period_trapezoidal(theta0_rad, n, omega):
    """
    Метод трапеций с обработкой сингулярности при θ → θ₀.
    Последний интервал вычисляется аналитически:
    ∫_{θ₀-h}^{θ₀} dθ/√(cos θ - cos θ₀) ≈ 2√(h/sin θ₀)
    """
    if theta0_rad <= 0:
        return 2 * np.pi / omega

    h = theta0_rad / n

    # Основная часть: трапеции на [0, θ₀-h]
    x = np.linspace(0, theta0_rad - h, n)
    f_vals = np.array([integrand(xi, theta0_rad) for xi in x])
    integral = h * (0.5 * f_vals[0] + np.sum(f_vals[1:-1]) + 0.5 * f_vals[-1])

    # Последний интервал: аналитически
    sin_theta0 = np.sin(theta0_rad)
    if sin_theta0 > 1e-10:
        integral += 2.0 * np.sqrt(h / sin_theta0)

    # Формула (5): T = (2√2/ω) · integral
    return (2 * np.sqrt(2) / omega) * integral


# ==================== ТОЧНОЕ ЗНАЧЕНИЕ ====================

def period_exact(theta0_rad, omega):
    """Точный период через эллиптический интеграл (формула 6-7)"""
    k = np.sin(theta0_rad / 2)
    return (4 / omega) * ellipk(k ** 2)


# ==================== ВЫВОД РЕЗУЛЬТАТОВ ====================

if __name__ == "__main__":
    angles_deg = [5, 10, 47.5, 54.4]
    n = 10000  # число разбиений

    print(f"{'Угол':<8} {'T_точное':<12} {'T_трап.':<12} {'Погрешность %':<12}")
    print("-" * 50)

    for theta0_deg in angles_deg:
        theta0_rad = np.radians(theta0_deg)
        T_exact = period_exact(theta0_rad, omega)
        T_trap = period_trapezoidal(theta0_rad, n, omega)
        error = abs(T_trap - T_exact) / T_exact * 100

        print(f"{theta0_deg:>5}°   {T_exact:>10.6f}   {T_trap:>10.6f}   {error:>10.6f}")

    print("-" * 50)
    print(f"\nЧисло разбиений: n = {n}")
    print(f"Длина нити: L = {L} м")