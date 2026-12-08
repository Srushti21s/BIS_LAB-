import random
def fitness(x):
    return x ** 2

NUM_CELLS = 100
GRID_SIZE = 10
ITERATIONS = 100
LOWER = -10
UPPER = 10

random.seed(42)
cells = [[random.uniform(LOWER, UPPER) for _ in range(GRID_SIZE)] for _ in range(GRID_SIZE)]

for iteration in range(ITERATIONS):
    new_cells = [row[:] for row in cells]
    for i in range(GRID_SIZE):
        for j in range(GRID_SIZE):
            # Find neighboring cells
            neighbors = [
                cells[(i - 1) % GRID_SIZE][j],
                cells[(i + 1) % GRID_SIZE][j],
                cells[i][(j - 1) % GRID_SIZE],
                cells[i][(j + 1) % GRID_SIZE]
            ]
            best_neighbor = min(neighbors, key=fitness)
            if fitness(best_neighbor) < fitness(cells[i][j]):
                new_cells[i][j] = best_neighbor
            else:
                new_position = cells[i][j] + random.uniform(-0.1, 0.1)
                new_position = max(LOWER, min(UPPER, new_position))
                if fitness(new_position) < fitness(cells[i][j]):
                    new_cells[i][j] = new_position
    cells = new_cells

best_solution = min([cell for row in cells for cell in row], key=fitness)

print("Parallel Cellular Algorithm Started!")
print()
print("Number of cells:", NUM_CELLS)
print("Grid size:", GRID_SIZE, "x", GRID_SIZE)
print("Maximum iterations:", ITERATIONS)
print()
print("Optimization Completed!")
print()
print("Best Solution:", round(best_solution, 4))
print("Best Fitness Value:", round(fitness(best_solution), 8))