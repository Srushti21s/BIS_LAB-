import random

POPULATION_SIZE = 50
CHROMOSOME_LENGTH = 5
MUTATION_RATE = 0.01
CROSSOVER_RATE = 0.8
GENERATIONS = 100

random.seed(42)

def fitness(chromosome):
    x = int("".join(map(str, chromosome)), 2)
    return x ** 2

population = [[random.randint(0, 1) for _ in range(CHROMOSOME_LENGTH)] for _ in range(POPULATION_SIZE)]

for generation in range(GENERATIONS):
    population.sort(key=fitness, reverse=True)
    new_population = [population[0][:]]

    while len(new_population) < POPULATION_SIZE:
        parent1 = random.choice(population[:10])
        parent2 = random.choice(population[:10])
        child1, child2 = parent1[:], parent2[:]

        if random.random() < CROSSOVER_RATE:
            point = random.randint(1, CHROMOSOME_LENGTH - 1)
            child1 = parent1[:point] + parent2[point:]
            child2 = parent2[:point] + parent1[point:]

        for child in [child1, child2]:
            for i in range(CHROMOSOME_LENGTH):
                if random.random() < MUTATION_RATE:
                    child[i] = 1 - child[i]
            new_population.append(child)
            if len(new_population) >= POPULATION_SIZE:
                break

    population = new_population

best = max(population, key=fitness)
best_x = int("".join(map(str, best)), 2)

print("Gene Expression Algorithm Started...")
print()
print("Population Size:", POPULATION_SIZE)
print("Chromosome Length:", CHROMOSOME_LENGTH)
print("Maximum Generations:", GENERATIONS)
print()
print("Optimization Completed!")
print()
print("Best Chromosome:", "".join(map(str, best)))
print("Best Solution:", best_x)
print("Best Fitness Value:", fitness(best))