import numpy as np
import matplotlib.pyplot as plt



def simulate (u, k, angle) :
    g = 9.81
    dt = 0.01

    vx = u * np.cos(np.radians(angle))
    vy = u * np.sin(np.radians(angle))
    x = 0
    y = 0

    xs = []
    ys = []

    while y >= 0 :
        xs.append(x)
        ys.append(y)

        speed = np.sqrt(vx**2 + vy**2)
        ax = -k * speed * vx
        ay = -g - k * speed * vy

        vx += ax * dt
        vy += ay * dt
        x += vx * dt
        y += vy * dt
    return xs, ys


u = float(input("Launch speed (m/s): "))
angle = float(input("Launch angle (degrees): "))
k = float(input("Drag coef k: "))


# with vs without air resistance
xs_no_air, ys_no_air = simulate(u, 0, angle)
xs_air, ys_air = simulate(u, k, angle)

plt.figure()
plt.plot(xs_no_air, ys_no_air, linestyle="--", label = "No air resistance")
plt.plot(xs_air, ys_air, label = "With air resistance")
plt.xlabel("Distance (m)")
plt.ylabel("Height (m)")
plt.title("Effect of air resistance")
plt.legend()
plt.grid(True)
plt.savefig("with vs without air resistance")


# Effect of drag strenggth 
plt.figure()

for drag in [0, 0.001, 0.002, 0.005] :
    xs, ys = simulate(u, drag, angle)
    plt.plot(xs, ys, label = f"k = {drag}")    
plt.xlabel("Distance (m)")
plt.ylabel("Height (m)")
plt.title("Effect of drag strength")
plt.legend()
plt.grid(True)
plt.savefig("Effect of K")


# Best lauch angle with drag
best_angle = 30
best_range = 0

for a in range(30, 51) :
    xs, ys = simulate(u, k, a)
    if(xs[-1] > best_range) :
        best_range = xs[-1]
        best_angle = a

print("Best angle = ", best_angle, "degrees")
print("Best range = ", round(best_range, 2), "m")


plt.show()