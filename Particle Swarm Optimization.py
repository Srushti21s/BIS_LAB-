
import random

def fitness(x):
    return x ** 2

NUM_PARTICLES = 20
ITERATIONS = 100
W = 0.5
C1 = 1.5
C2 = 1.5

random.seed(42)

particles = [random.uniform(-10, 10) for _ in range(NUM_PARTICLES)]
velocities = [random.uniform(-1, 1) for _ in range(NUM_PARTICLES)]

pbest = particles[:]
pbest_fitness = [fitness(x) for x in particles]

gbest_index = pbest_fitness.index(min(pbest_fitness))
gbest = pbest[gbest_index]

for iteration in range(ITERATIONS):
    for i in range(NUM_PARTICLES):

        # Evaluate fitness
        current_fitness = fitness(particles[i])

        # Update personal best
        if current_fitness < fitness(pbest[i]):
            pbest[i] = particles[i]

        # Update global best
        if fitness(pbest[i]) < fitness(gbest):
            gbest = pbest[i]

        # Update velocity
        r1 = random.random()
        r2 = random.random()

        velocities[i] = (
            W * velocities[i]
            + C1 * r1 * (pbest[i] - particles[i])
            + C2 * r2 * (gbest - particles[i])
        )

        # Update position
        particles[i] = particles[i] + velocities[i]
        particles[i] = max(-10, min(10, particles[i]))

print("Particle Swarm Optimization")
print("---------------------------")
print("Best Position:", round(gbest, 6))
print("Minimum Fitness:", round(fitness(gbest), 8))