import math

def quadratic_solutions(a, b, c):
    """
    Devuelve las cuatro soluciones:
    x_plus, x_minus  (fórmula estándar)
    xprime_plus, xprime_minus  (fórmula racionalizada)
    """
    disc = b**2 - 4*a*c
    sqrt_disc = math.sqrt(disc)

    # Fórmulas estándar
    x_plus  = (-b + sqrt_disc) / (2*a)
    x_minus = (-b - sqrt_disc) / (2*a)

    # Fórmulas racionalizadas
    # OJO: el signo es el mismo arriba y abajo para cada raíz
    xprime_plus  = (-2*c) / (b + sqrt_disc)
    xprime_minus = (-2*c) / (b - sqrt_disc)

    return x_plus, x_minus, xprime_plus, xprime_minus


def test_cancellation(b=1.0, c=1.0, max_n=15):
    """
    Reduce a = 10^{-n} para n = 1..max_n
    Calcula y muestra las 4 raíces en cada caso.
    Sirve para observar la pérdida de precisión.
    """
    print("n\t a\t\t x+ (std)\t x+ (rational)\t x- (std)\t x- (rational)")
    print("-"*100)

    for n in range(1, max_n+1):
        a = 10.0**(-n)
        x_plus, x_minus, xp_plus, xp_minus = quadratic_solutions(a, b, c)

        print(f"{n}\t {a:.1e}\t {x_plus:.8f}\t {xp_plus:.8f}\t {x_minus:.8f}\t {xp_minus:.8f}")


# Ejecutar prueba
test_cancellation()
