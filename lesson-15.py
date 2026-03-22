# =============================
# Matplotlib Tasks - All in One File
# =============================

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# -----------------------------
# 1. Basic Plotting
# -----------------------------
x = np.linspace(-10, 10, 400)
y = x**2 - 4*x + 4

plt.figure()
plt.plot(x, y)
plt.title("f(x) = x^2 - 4x + 4")
plt.xlabel("x")
plt.ylabel("f(x)")
plt.grid(True)
plt.show()


# -----------------------------
# 2. Sine and Cosine Plot
# -----------------------------
x = np.linspace(0, 2*np.pi, 400)

plt.figure()
plt.plot(x, np.sin(x), linestyle='-', marker='o', color='blue', markevery=40, label='sin(x)')
plt.plot(x, np.cos(x), linestyle='--', marker='x', color='red', markevery=40, label='cos(x)')
plt.title("Sine and Cosine Functions")
plt.xlabel("x")
plt.ylabel("Value")
plt.legend()
plt.grid(True)
plt.show()


# -----------------------------
# 3. Subplots (2x2 Grid)
# -----------------------------
fig, axs = plt.subplots(2, 2, figsize=(10, 8))

x = np.linspace(-5, 5, 400)

axs[0, 0].plot(x, x**3, color='purple')
axs[0, 0].set_title("f(x) = x^3")
axs[0, 0].set_xlabel("x")
axs[0, 0].set_ylabel("y")

axs[0, 1].plot(x, np.sin(x), color='green')
axs[0, 1].set_title("f(x) = sin(x)")
axs[0, 1].set_xlabel("x")
axs[0, 1].set_ylabel("y")

axs[1, 0].plot(x, np.exp(x), color='orange')
axs[1, 0].set_title("f(x) = e^x")
axs[1, 0].set_xlabel("x")
axs[1, 0].set_ylabel("y")

x_log = np.linspace(0, 5, 400)
axs[1, 1].plot(x_log, np.log(x_log+1), color='brown')
axs[1, 1].set_title("f(x) = log(x+1)")
axs[1, 1].set_xlabel("x")
axs[1, 1].set_ylabel("y")

plt.tight_layout()
plt.show()


# -----------------------------
# 4. Scatter Plot
# -----------------------------
x = np.random.uniform(0, 10, 100)
y = np.random.uniform(0, 10, 100)

plt.figure()
plt.scatter(x, y, c=np.random.rand(100), marker='o')
plt.title("Random Scatter Plot")
plt.xlabel("X values")
plt.ylabel("Y values")
plt.grid(True)
plt.show()


# -----------------------------
# 5. Histogram
# -----------------------------
data = np.random.normal(0, 1, 1000)

plt.figure()
plt.hist(data, bins=30, alpha=0.7)
plt.title("Histogram of Normally Distributed Data")
plt.xlabel("Value")
plt.ylabel("Frequency")
plt.show()


# -----------------------------
# 6. 3D Surface Plot
# -----------------------------
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

x = np.linspace(-5, 5, 100)
y = np.linspace(-5, 5, 100)
X, Y = np.meshgrid(x, y)
Z = np.cos(X**2 + Y**2)

surface = ax.plot_surface(X, Y, Z, cmap='viridis')
fig.colorbar(surface)

ax.set_title("3D Surface Plot of cos(x^2 + y^2)")
ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Z")

plt.show()


# -----------------------------
# 7. Bar Chart
# -----------------------------
products = ['Product A', 'Product B', 'Product C', 'Product D', 'Product E']
sales = [200, 150, 250, 175, 225]

plt.figure()
plt.bar(products, sales, color=['blue', 'green', 'red', 'purple', 'orange'])
plt.title("Sales Data for Products")
plt.xlabel("Products")
plt.ylabel("Sales")
plt.show()


# -----------------------------
# 8. Stacked Bar Chart
# -----------------------------
periods = ['T1', 'T2', 'T3', 'T4']
catA = [10, 15, 20, 25]
catB = [20, 25, 15, 10]
catC = [15, 10, 25, 20]

plt.figure()
plt.bar(periods, catA, label='Category A')
plt.bar(periods, catB, bottom=catA, label='Category B')

bottom_stack = np.array(catA) + np.array(catB)
plt.bar(periods, catC, bottom=bottom_stack, label='Category C')

plt.title("Stacked Bar Chart")
plt.xlabel("Time Periods")
plt.ylabel("Values")
plt.legend()
plt.show()
