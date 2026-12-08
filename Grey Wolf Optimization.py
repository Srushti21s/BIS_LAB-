import random
def fitness(x):
    return x ** 2

NUM_WOLVES = 30
ITERATIONS = 100
LOWER = -10
UPPER = 10

random.seed(42)
wolves = [random.uniform(LOWER, UPPER) for _ in range(NUM_WOLVES)]

for iteration in range(ITERATIONS):
    wolves.sort(key=fitness)
    alpha, beta, delta = wolves[0], wolves[1], wolves[2]
    a = 2 - (2 * iteration / ITERATIONS)
    new_wolves = []

    for wolf in wolves:
        positions = []
        for leader in [alpha, beta, delta]:
            r1, r2 = random.random(), random.random()
            A = 2 * a * r1 - a
            C = 2 * r2
            D = abs(C * leader - wolf)
            X = leader - A * D
            positions.append(X)

        new_position = sum(positions) / 3
        new_position = max(LOWER, min(UPPER, new_position))
        new_wolves.append(new_position)

    wolves = new_wolves

best_solution = min(wolves, key=fitness)

print("  Started...")
print()
print("Number of wolves:", NUM_WOLVES)
print("Maximum iterations:", ITERATIONS)
print()
print("Optimization Completed!")
print()
print("Best Position:", round(best_solution, 4))
print("Best Fitness Value:", round(fitness(best_solution), 8))
print()
print("Best Solution Found:", round(best_solution, 4))