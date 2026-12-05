from vpython import *

scene = canvas(title="Solar System", width=1000, height=800, background=color.black)
scene.autoscale = False
scene.range = 3e11

G = 6.674e-11
M = 1.989e30
dt = 3600

sun = sphere(pos=vector(0, 0, 0), radius=1e10, color=color.yellow, emissive=True)

planets = []


def make_planet(distance, radius, col):
    p = sphere(pos=vector(distance, 0, 0), radius=radius, color=col, make_trail=True)
    p.velocity = vector(0, sqrt(G * M / distance), 0)
    planets.append(p)


make_planet(5.79e10, 2e9, color.gray(0.6))   # Mercury
make_planet(1.082e11, 3e9, color.orange)     # Venus
make_planet(1.496e11, 3e9, color.blue)       # Earth
make_planet(2.279e11, 2.5e9, color.red)      # Mars

while True:
    rate(100)
    for p in planets:
        r = sun.pos - p.pos
        a = norm(r) * G * M / mag(r) ** 2
        p.velocity = p.velocity + a * dt
        p.pos = p.pos + p.velocity * dt