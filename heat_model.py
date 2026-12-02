"""1D slab conduction with symmetry at center and convection at surface."""
import numpy as np


def simulate(alpha, conductivity, thickness_cm, initial_C=4.0,
             oven_C=175.0, h=15.0, hours=4.0, nodes=50):
    """Return time (seconds) and CENTER temperature (C)."""
    if not (alpha > 0 and conductivity > 0 and thickness_cm > 0 and h > 0):
        raise ValueError('Material properties, thickness and h must be positive.')
    if nodes < 5 or hours <= 0 or oven_C <= initial_C:
        raise ValueError('Use at least 5 nodes, positive hours, oven hotter than food.')

    L = thickness_cm / 200.0  # full thickness cm -> half-thickness meters
    dx = L / nodes
    bi = h * dx / conductivity
    r = 0.45 / (1.0 + bi)  # stable explicit step, below limit
    dt = r * dx**2 / alpha
    steps = int(np.ceil(hours * 3600 / dt))

    temperature = np.full(nodes + 1, initial_C, dtype=float)
    times = np.arange(steps + 1) * dt
    center = np.empty(steps + 1)
    center[0] = initial_C

    for i in range(steps):
        old = temperature.copy()
        temperature[1:-1] = old[1:-1] + r * (old[2:] - 2*old[1:-1] + old[:-2])
        temperature[0] = old[0] + 2*r*(old[1] - old[0])
        temperature[-1] = old[-1] + 2*r*(old[-2] - old[-1] - bi*(old[-1] - oven_C))
        center[i + 1] = temperature[0]
    return times, center


def target_minutes(times, centers, target_C):
    """First crossing time, linearly interpolated; nan if not reached."""
    if centers[0] >= target_C:
        return 0.0
    hits = np.flatnonzero(centers >= target_C)
    if len(hits) == 0:
        return float('nan')
    i = int(hits[0])
    fraction = (target_C - centers[i-1]) / (centers[i] - centers[i-1])
    return (times[i-1] + fraction*(times[i] - times[i-1])) / 60.0
