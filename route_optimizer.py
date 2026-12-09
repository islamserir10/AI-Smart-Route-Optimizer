
from itertools import permutations
from math import dist

# AI Smart Route Optimizer
# Building AI course project

# Simulated delivery locations (coordinates in km)
locations = {
    "Warehouse": (0, 0),
    "Customer A": (4, 8),
    "Customer B": (10, 3),
    "Customer C": (2, 5),
    "Customer D": (7, 9)
}

START = "Warehouse"
FUEL_CONSUMPTION = 0.08
FUEL_PRICE = 45
CO2_PER_LITER = 2.31


def route_distance(route):
    return sum(
        dist(locations[a], locations[b])
        for a, b in zip(route, route[1:])
    )


customers = [
    name for name in locations if name != START
]

original_route = [START] + customers + [START]
original_distance = route_distance(original_route)

best_route = None
best_distance = float("inf")

# Search all possible delivery routes
for order in permutations(customers):
    route = [START] + list(order) + [START]
    distance = route_distance(route)

    if distance < best_distance:
        best_distance = distance
        best_route = route

fuel = best_distance * FUEL_CONSUMPTION
cost = fuel * FUEL_PRICE
emissions = fuel * CO2_PER_LITER

savings = (
    (original_distance - best_distance)
    / original_distance * 100
)

print("=" * 45)
print("AI SMART ROUTE OPTIMIZER")
print("=" * 45)

print("Original route:", " -> ".join(original_route))
print("Optimized route:", " -> ".join(best_route))

print(f"Original distance: {original_distance:.2f} km")
print(f"Optimized distance: {best_distance:.2f} km")
print(f"Distance reduction: {savings:.2f}%")
print(f"Estimated fuel: {fuel:.2f} liters")
print(f"Estimated cost: {cost:.2f} DZD")
print(f"Estimated CO2: {emissions:.2f} kg")

print("=" * 45)
