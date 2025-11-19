from vpython import *
import numpy as np
import random
from math import sqrt, log, cos, sin, pi

# --- Parámetros generales ---
Maxx = 600
Maxy = 600
rad = 20.0           # Radio inicial donde aparecen las partículas
size = 101           # Tamaño del grid (impar para tener centro exacto)
center = size // 2
grid = np.zeros((size, size))
max_particles = 400  # Número de partículas que quieres formar

# --- Escena 3D ---
scene = canvas(width=Maxx, height=Maxy, title='Diffusion Limited Aggregation',
               range=rad*1.5, background=color.black)
scene.center = vector(0, 0, 0)

# --- Texto informativo ---
counter_label = label(pos=vector(-rad*1.2, rad*1.2, 0), text='Particles: 0', height=16, box=False, color=color.white)

# --- Partícula inicial fija ---
grid[center, center] = 1
sphere(pos=vector(0, 0, 0), radius=0.4, color=color.green)

# --- Anillo guía ---
ring(pos=vector(0, 0, 0), axis=vector(0, 0, 1), radius=rad, thickness=0.15, color=color.cyan)

# --- Partícula móvil ---
ball = sphere(radius=0.4, color=color.yellow)

# --- Función gaussiana (distancia aleatoria) ---
def gauss_ran():
    r1 = random.random()
    r2 = random.random()
    fac = sqrt(-2 * log(r1))
    return fac * cos(2 * pi * r2)

# --- Función para color según distancia ---
def color_by_distance(x, y):
    d = sqrt(x**2 + y**2)
    f = min(d / (rad * 1.5), 1.0)
    # Interpola entre verde (cerca) y rojo (lejos)
    return vector(f, 1 - f, 0)

# --- Bucle principal ---
particles = 0

while particles < max_particles:
    # Nueva partícula en el borde
    angle = 2 * pi * random.random()
    x = rad * cos(angle)
    y = rad * sin(angle)
    hit = False

    # Cada vez que agregamos más partículas, aumentamos velocidad
    speed = min(2000, 200 + particles * 3)

    while not hit and (x**2 + y**2) < (rad*1.5)**2:
        x += random.choice([-1, 1])
        y += random.choice([-1, 1])

        gx = int(center + x)
        gy = int(center + y)

        if 1 <= gx < size-1 and 1 <= gy < size-1:
            if (grid[gx+1, gy] + grid[gx-1, gy] + grid[gx, gy+1] + grid[gx, gy-1]) >= 1:
                grid[gx, gy] = 1
                sphere(pos=vector(x, y, 0), radius=0.4, color=color_by_distance(x, y))
                particles += 1
                counter_label.text = f"Particles: {particles}"
                hit = True

        ball.pos = vector(x, y, 0)
        rate(speed)

print("✅ Simulación completada.")
