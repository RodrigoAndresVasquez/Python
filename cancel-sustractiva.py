# Ejemplo clásico de cancelación sustractiva en Python

# Paso 1: Definir a
a = 4/3
print("a =", a)

# Paso 2: Restar 1 para obtener b
b = a - 1
print("b =", b)

# Paso 3: Multiplicar b por 3
c = 3 * b
print("c =", c)

# Paso 4: Restar c de 1
e = 1 - c
print("e =", e)

# Explicación:
# - Matemáticamente e debería ser 0
# - En punto flotante aparece un número muy pequeño (~2.22e-16)
#   debido a la cancelación sustractiva
