
import random
import math

cities = {
    'A': (0, 0),
    'B': (2, 6),
    'C': (5, 3),
    'D': (6, 7),
    'E': (8, 2)
}

city_names = list(cities.keys())
n = len(city_names)

distance = [[0] * n for _ in range(n)]

for i in range(n):
    for j in range(n):
        if i != j:
            x1, y1 = cities[city_names[i]]
            x2, y2 = cities[city_names[j]]
            distance[i][j] = math.sqrt(
                (x2 - x1)**2 + (y2 - y1)**2
            )

NUM_ANTS = 10
ITERATIONS = 50
ALPHA = 1
BETA = 2
RHO = 0.5
Q = 100

pheromone = [
    [1.0 if i != j else 0 for j in range(n)]
    for i in range(n)
]

best_route = None
best_distance = float('inf')

random.seed(42)

for iteration in range(ITERATIONS):
    all_routes = []

    for ant in range(NUM_ANTS):

        # Construct a route
        route = [random.randint(0, n - 1)]

        while len(route) < n:
            current = route[-1]

            unvisited = [
                city for city in range(n)
                if city not in route
            ]

            # Calculate transition probabilities
            probabilities = []

            for city in unvisited:
                value = (
                    pheromone[current][city] ** ALPHA
                    * (1 / distance[current][city]) ** BETA
                )
                probabilities.append(value)

            total = sum(probabilities)
            probabilities = [p / total for p in probabilities]

            next_city = random.choices(
                unvisited, weights=probabilities, k=1
            )[0]

            route.append(next_city)

        # Calculate total route distance
        total_distance = sum(
            distance[route[i]][route[i + 1]]
            for i in range(n - 1)
        )

        total_distance += distance[route[-1]][route[0]]

        all_routes.append((route, total_distance))

        # Update best route
        if total_distance < best_distance:
            best_distance = total_distance
            best_route = route[:]

    # Pheromone evaporation
    for i in range(n):
        for j in range(n):
            pheromone[i][j] *= (1 - RHO)

    # Pheromone deposit
    for route, length in all_routes:
        deposit = Q / length

        for i in range(n):
            a = route[i]
            b = route[(i + 1) % n]

            pheromone[a][b] += deposit
            pheromone[b][a] += deposit

print("Ant Colony Optimization")
print("-----------------------")
print("Best Route:", end=" ")

for city in best_route:
    print(city_names[city], end=" -> ")

print(city_names[best_route[0]])
print("Shortest Distance:", round(best_distance, 2))