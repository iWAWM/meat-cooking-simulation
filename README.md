# Meat Cooking Heat Transfer Simulation

## About
This project uses Python to estimate how long it takes for
the center of a piece of meat to reach a target temperature.

The user enters the food's macros, thickness, and cooking
temperatures. The program uses heat transfer equations to
estimate cooking time and create a graph.

## How to Run
1. Open .ipynb in Google Colab.
2. Click Runtime > Run all.
3. Enter the food's information when prompted.
4. View the cooking time, graph, and results.

## Files
- food_properties.py: Calculates thermal properties.
- heat_model.py: Simulates heat transfer.
- run_project.py: Takes inputs and displays results.
- verification.py: Tests the simulation.
- outputs/: Stores the graph and CSV results.

## Requirements
- Python
- NumPy
- Pandas
- Matplotlib

## Limitations
The model assumes the food is a flat slab and uses
constant thermal properties and oven temperature.
Results are estimates, not guaranteed cooking times.
