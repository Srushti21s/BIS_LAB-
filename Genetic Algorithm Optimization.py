
import random

def fitness(chromosome):
    x = int("".join(map(str, chromosome)), 2)
    return x ** 2

POP_SIZE = 10
CHROMOSOME_LENGTH = 5
MUTATION_RATE = 0.01
CROSSOVER_RATE = 0.8
GENERATIONS = 100

random.seed(42)

population = [
    [random.randint(0, 1) for _ in range(CHROMOSOME_LENGTH)]
    for _ in range(POP_SIZE)
]

def selection(population):
    candidates = random.sample(population, 3)
    return max(candidates, key=fitness)[:]

def crossover(parent1, parent2):
    if random.random() < CROSSOVER_RATE:
        point = random.randint(1, CHROMOSOME_LENGTH - 1)
        child1 = parent1[:point] + parent2[point:]
        child2 = parent2[:point] + parent1[point:]
    else:
        child1 = parent1[:]
        child2 = parent2[:]
    return child1, child2

def mutation(chromosome):
    for i in range(CHROMOSOME_LENGTH):
        if random.random() < MUTATION_RATE:
            chromosome[i] = 1 - chromosome[i]
    return chromosome

for generation in range(GENERATIONS):
    population.sort(key=fitness, reverse=True)

    # Preserve the best chromosome
    new_population = [population[0][:]]

    while len(new_population) < POP_SIZE:
        parent1 = selection(population)
        parent2 = selection(population)

        child1, child2 = crossover(parent1, parent2)
        child1 = mutation(child1)
        child2 = mutation(child2)

        new_population.append(child1)

        if len(new_population) < POP_SIZE:
            new_population.append(child2)

    population = new_population

best = max(population, key=fitness)
best_x = int("".join(map(str, best)), 2)
best_fitness = fitness(best)

# Display results
print("Genetic Algorithm Optimization")
print("--------------------------------")
print("Best Chromosome:", best)
print("Best Solution (x):", best_x)
print("Maximum Fitness:", best_fitness)
