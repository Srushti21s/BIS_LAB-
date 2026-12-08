
import random
import math

def fitness(x):
    return x ** 2

NUM_NESTS = 20
ITERATIONS = 100
PA = 0.25
LOWER = -10
UPPER = 10

random.seed(42)

nests = [
    random.uniform(LOWER, UPPER)
    for _ in range(NUM_NESTS)
]

for iteration in range(ITERATIONS):
    for i in range(NUM_NESTS):
        step = random.gauss(0, 1)

        new_solution = nests[i] + step
        new_solution = max(LOWER, min(UPPER, new_solution))

        j = random.randint(0, NUM_NESTS - 1)

        if fitness(new_solution) < fitness(nests[j]):
            nests[j] = new_solution

    for i in range(NUM_NESTS):
        if random.random() < PA:
            nests[i] = random.uniform(LOWER, UPPER)

    nests.sort(key=fitness)

best_solution = min(nests, key=fitness)

print("Cuckoo Search Algorithm")
print("-----------------------")
print("Best Solution:", round(best_solution, 6))
print("Best Fitness Value:", round(fitness(best_solution), 8))