"""User interface, graph, and summary output for meat cooking simulation."""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from food_properties import make_food, properties
from heat_model import simulate, target_minutes

OUTPUT = Path('outputs')
OUTPUT.mkdir(exist_ok=True)


def ask_number(label, default):
    """Empty input uses the default; otherwise requires a number."""
    answer = input(f'{label} [{default}]: ').strip()
    return float(answer) if answer else float(default)


def run():
    print('Enter values PER 100 g of raw food. Press Enter for a default.')
    name = input('Food name [Chicken breast]: ').strip() or 'Chicken breast'
    protein = ask_number('Protein (g)', 23)
    fat = ask_number('Fat (g)', 2)
    carbs = ask_number('Carbohydrates (g)', 0)
    ash = ask_number('Ash/minerals (g; assumption if unknown)', 1)
    water_answer = input('Water (g; Enter = remaining mass estimate): ').strip()
    water = float(water_answer) if water_answer else None
    food = make_food(name, protein, fat, carbs, ash, water)

    thickness = ask_number('Total thickness (cm)', 5)
    oven = ask_number('Oven temperature (C)', 175)
    initial = ask_number('Starting center temperature (C)', 4)
    target = ask_number('Target center temperature (C; YOU must verify)', 74)
    if not 0 <= initial < target < oven <= 300:
        raise ValueError('Require 0 <= starting temp < target < oven <= 300 C.')

    k, rho, cp, alpha = properties(food)
    times, centers = simulate(alpha, k, thickness, initial, oven)
    minutes = target_minutes(times, centers, target)

    print(f'\nFood: {name} | estimated water = {food["water"]:.1f} g/100 g')
    print(f'k = {k:.3f} W/(m K); density = {rho:.0f} kg/m3')
    print(f'cp = {cp:.0f} J/(kg K); diffusivity = {alpha:.2e} m2/s')
    if np.isnan(minutes):
        print('Target not reached within 4 hours in this simulation.')
    else:
        print(f'MODEL estimate to target: {minutes:.1f} min')
        print(f'80% of model time (early monitoring reference): {0.8*minutes:.1f} min')

    fig, ax = plt.subplots(figsize=(8, 5), facecolor='white')
    ax.plot(times/60, centers, label=f'{name} center temperature')
    ax.axhline(target, color='gray', linestyle='--', label=f'Target: {target:g} C')
    ax.set(xlabel='Time (min)', ylabel='Center temperature (C)',
           title=f'1D slab model: {thickness:g} cm, oven {oven:g} C')
    ax.legend()
    ax.grid(alpha=0.3)
    fig.savefig(OUTPUT / 'temperature_plot.png', dpi=200, bbox_inches='tight', facecolor='white')
    plt.show()

    row = {**food, 'thickness_cm': thickness, 'oven_C': oven,
           'initial_C': initial, 'target_C': target, 'k_W_mK': k,
           'density_kg_m3': rho, 'cp_J_kgK': cp, 'alpha_m2_s': alpha,
           'time_to_target_min': minutes}
    summary = pd.DataFrame([row])
    summary.to_csv(OUTPUT / 'results.csv', index=False)
    print('Saved outputs/results.csv and outputs/temperature_plot.png')
    return food, summary


if __name__ == '__main__':
    run()
