# Projectile Motion with Air Resistance

A Python simulation of projectile motion with quadratic air resistance, built with NumPy and Matplotlib.

# What it does

1) Takes launch speed, launch angle, and drag coefficient `k` as user inputs
2) Simulates the flight in small time steps using Euler's method
3) Compares trajectories with and without air resistance
4) Compares different drag strengths
5) Finds the launch angle (30-50 degrees) that gives maximum range with drag

# Physics

Drag force is proportional to speed squared and acts opposite to the motion. Splitting it into x and y components gives the drag accelerations:

{ax = -k * speed * vx
ay = -g - k * speed * vy}

(where `k` bundles air density, projectile size/shape, and mass into one coefficient. Because velocity changes continuously, the flight is simulated step by step with `dt = 0.01 s` instead of using the standard no-drag formulas)

# Example run

Launch speed 50 m/s, angle 45 degrees, `k = 0.002`:

- Without air resistance: range about 254.6 m, maximum height about 63.7 m
- With air resistance: range 185.19 m, maximum height 52.97 m
- Best launch angle with drag: about 43 degrees, slightly below the no-drag optimum of 45 degrees

# Observations

- Air resistance reduces both range and maximum height.
- The trajectory is not symmetric: the falling side is steeper because horizontal speed keeps decreasing during flight.
- Stronger drag (larger `k`) gives a shorter, lower trajectory.
- The maximum-range angle drops below 45 degrees when drag is present.

# Graphs

![With vs without air resistance](with vs without air resistance.png)

![Effect of drag strength](effect of k.png)

# How to run


python projectile_drag.py


Enter launch speed, launch angle, and drag coefficient when asked. Try `50`, `45`, and `0.002` to reproduce the example above.

# What I learned

- Why drag acceleration is "-k * speed * vx" in the x-direction
- Euler time-stepping for motion where velocity changes continuously
- Storing positions in lists to plot a trajectory
