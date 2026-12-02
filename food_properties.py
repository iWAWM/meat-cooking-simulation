"""Estimate food properties using Choi-Okos component correlations."""

# Coefficients are (a, b, c) for property = a + b*T + c*T**2.
# T is in degrees Celsius. Properties are evaluated at 20 C throughout.
# Source: Choi and Okos (1986), as tabulated in food engineering references.
K = {
    'water': (0.57109, 1.7625e-3, -6.7036e-6),
    'protein': (0.17881, 1.1958e-3, -2.7178e-6),
    'fat': (0.18071, -2.7604e-4, -1.7749e-7),
    'carbs': (0.20141, 1.3874e-3, -4.3312e-6),
    'ash': (0.32962, 1.4011e-3, -2.9069e-6),
}
RHO = {
    'water': (997.18, 3.1439e-3, -3.7574e-3),
    'protein': (1329.9, -0.5184, 0),
    'fat': (925.59, -0.41757, 0),
    'carbs': (1599.1, -0.31046, 0),
    'ash': (2423.8, -0.28063, 0),
}
CP = {
    'water': (4.1762, -9.0864e-5, 5.4731e-6),
    'protein': (2.0082, 1.2089e-3, -1.3129e-6),
    'fat': (1.9842, 1.4733e-3, -4.8008e-6),
    'carbs': (1.5488, 1.9625e-3, -5.9399e-6),
    'ash': (1.0926, 1.8896e-3, -3.6817e-6),
}


def make_food(name, protein, fat, carbs, ash=1.0, water=None):  # Dont input food here. The inputs are below.
    """Amounts are grams per 100 g. If unknown, water is mass balance remainder."""
    values = [float(protein), float(fat), float(carbs), float(ash)]
    if any(x < 0 for x in values):
        raise ValueError('Macronutrients and ash must be nonnegative.')
    remainder = 100.0 - sum(values)
    if remainder < -1e-8:
        raise ValueError('Protein + fat + carbs + ash cannot exceed 100 g.')
    if water is None:
        water = max(0.0, remainder)
        if not abs(sum(values) + water - 100) < 1e-6:
            raise ValueError('Composition does not sum to 100 g.')
    else:
        water = float(water)
        if water < 0 or abs(sum(values) + water - 100) > 0.5:
            raise ValueError('Water + protein + fat + carbs + ash must total about 100 g.')
        # Normalize small rounding errors from food labels.
        scale = 100.0 / (sum(values) + water)
        values = [x * scale for x in values]
        water *= scale
    return dict(name=name, water=water, protein=values[0], fat=values[1],
                carbs=values[2], ash=values[3])


def polynomial(coefficients, temperature):
    a, b, c = coefficients
    return a + b * temperature + c * temperature**2


def properties(food, temperature=20.0):
    """Return thermal conductivity, density, heat capacity, diffusivity."""
    ingredients = ['water', 'protein', 'fat', 'carbs', 'ash']
    masses = {item: food[item] / 100.0 for item in ingredients}  #convert grams into mass function. This goes through every item in the list and makes it a decimal (/100)
    component_density = {item: polynomial(RHO[item], temperature) for item in ingredients} #calculate each components density
    density = 1.0 / sum(masses[item] / component_density[item] for item in ingredients) #calculating the density of the entire food based on the components. Need a combined density
    volume_fraction = {item: masses[item] * density / component_density[item]  #how much volume each ingredient takes up
                       for item in ingredients}
    conductivity = sum(volume_fraction[item] * polynomial(K[item], temperature) #calc themral conductivity. (how well heat travels through)
                       for item in ingredients)
    heat_capacity = 1000 * sum(masses[item] * polynomial(CP[item], temperature) #
                               for item in ingredients)
    diffusivity = conductivity / (density * heat_capacity)
    return conductivity, density, heat_capacity, diffusivity
