from vpython import *
import random

random.seed(None)

jmax = 2000
x = 0.0
y = 0.0

# Crear gráfico 2D con ejes
graph1 = graph(width=500, height=500, title='Random Walk', xtitle='x', ytitle='y',
               xmax=10, xmin=-10, ymax=10, ymin=-10)

# Crear curva amarilla
pts = gcurve(color=color.yellow)

for i in range(jmax + 1):
    pts.plot(pos=(x, y))
    x += (random.random() - 0.5) * 2.0
    y += (random.random() - 0.5) * 2.0
    pts.plot(pos=(x, y))
    rate(10)
