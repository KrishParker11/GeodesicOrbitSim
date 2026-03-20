import math
import matplotlib.pyplot as plt

# Initial position
x = 1.0
y = 0.0

# Initial velocity
vx = 0.0
vy = 1.4

# Constants
GM = 1.0
dt = 0.01

# Store positions
xs = []
ys = []

# Simulation loop
for i in range(5000):
    r = math.sqrt(x**2 + y**2)

    ax = -GM * x / r**3
    ay = -GM * y / r**3

    vx += ax * dt
    vy += ay * dt

    x += vx * dt
    y += vy * dt

    xs.append(x)
    ys.append(y)

# Plot orbit
plt.plot(xs, ys)
plt.scatter(0, 0)  # central mass
plt.xlabel("x")
plt.ylabel("y")
plt.title("Orbital Motion")
plt.axis("equal")
plt.show()