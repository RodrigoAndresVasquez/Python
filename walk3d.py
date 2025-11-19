from vpython import *
import numpy as np
import random
from math import sqrt, log, cos, sin, pi

# --- Parámetros generales ---
Maxx = 500
Maxy = 500
rad = 20.0          # Radio inicial de aparición
size = 101          # Tamaño del grid (impar para tener centro exacto)
center = size // 2  # Centro del grid
grid = np.zeros((size, size))

# --- Escena 3D ---
scene = canvas(width=Maxx, height=Maxy, title='Diffusion Limited Aggregation', range=rad*1.5)
scene.center = vector(0, 0, 0)

# --- Partícula inicial fija ---
grid[center, center] = 1
sphere(pos=vector(0, 0, 0), radius=0.5, color=color.green)

# --- Anillo guía ---
ring(pos=vector(0, 0, 0), axis=vector(0, 0, 1), radius=rad, thickness=0.2, color=color.cyan)

# --- Partícula móvil ---
ball = sphere(radius=0.5, color=color.yellow)

# --- Función gaussiana (distancia aleatoria) ---
def gauss_ran():
    r1 = random.random()
    r2 = random.random()
    fac = sqrt(-2 * log(r1))
    return fac * cos(2 * pi * r2)

# --- Bucle principal ---
particles = 0
max_particles = 200  # Cuántas partículas quieres agregar

while particles < max_particles:
    # Nueva partícula que empieza en el borde
    angle = 2 * pi * random.random()
    x = rad * cos(angle)
    y = rad * sin(angle)
    hit = False

    while not hit and (x**2 + y**2) < (rad*1.5)**2:
        # Movimiento aleatorio pequeño
        x += random.choice([-1, 1])
        y += random.choice([-1, 1])

        # Convertir coordenadas a índices del grid
        gx = int(center + x)
        gy = int(center + y)

        # Comprobar que está dentro del grid
        if 1 <= gx < size-1 and 1 <= gy < size-1:
            # Revisar vecinos
            if (grid[gx+1, gy] + grid[gx-1, gy] + grid[gx, gy+1] + grid[gx, gy-1]) >= 1:
                grid[gx, gy] = 1
                sphere(pos=vector(x, y, 0), radius=0.5, color=color.yellow)
                hit = True
                particles += 1

        # Mover la bola visual
        ball.pos = vector(x, y, 0)
        rate(1000)

print("Simulación terminada.")
