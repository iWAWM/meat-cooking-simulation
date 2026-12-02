"""Check numerical convergence and a physical trend before reporting results."""
import numpy as np
from food_properties import make_food, properties
from heat_model import simulate, target_minutes

food = make_food('Example chicken', protein=23, fat=2, carbs=0, ash=1)
k, rho, cp, alpha = properties(food)


def cook_time(thickness_cm, nodes):
    time, center = simulate(alpha, k, thickness_cm, nodes=nodes)
    return target_minutes(time, center, 74)


def run_tests():
    print('TEST 1: Finer grids should give similar predicted times')
    sizes = [20, 40, 80]
    values = [cook_time(5, n) for n in sizes]
    for n, value in zip(sizes, values):
        print(f'  nodes={n:3d}: {value:.2f} minutes')
    relative_change = abs(values[-1] - values[-2]) / values[-1]
    print(f'  Change from 40 to 80 nodes = {100*relative_change:.3f}%')
    assert all(np.isfinite(values))
    assert relative_change < 0.02, 'Grid convergence check failed'

    print('\nTEST 2: Thick pieces should take longer')
    thicknesses = [3, 5, 7]
    times = [cook_time(d, 40) for d in thicknesses]
    for d, t in zip(thicknesses, times):
        print(f'  {d} cm: {t:.2f} minutes')
    assert times[0] < times[1] < times[2], 'Thickness trend check failed'

    print('\nTEST 3: Initial center temperature equals requested starting temperature')
    t, tc = simulate(alpha, k, 5, initial_C=10)
    assert tc[0] == 10
    assert np.all(tc >= 10 - 1e-8) and np.all(tc <= 175 + 1e-8)
    print('  Initial value and physical temperature bounds passed')
    print('\nAll numerical checks passed (not experimental validation).')


if __name__ == '__main__':
    run_tests()
