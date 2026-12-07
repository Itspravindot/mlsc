# EXPERIMENT 8: GENETIC ALGORITHM FOR OPTIMIZATION
import random

# Fitness function
def fitness(x):
    return x * x


# Initial population
pop = [2, 5, 8, 10, 15]

for i in range(10):

    # Selection
    pop.sort(key=fitness, reverse=True)
    p1, p2 = pop[0], pop[1]

    # Crossover
    child = (p1 + p2) // 2

    # Mutation
    if random.random() < 0.2:
        child = random.randint(1, 20)

    # Replacement
    pop[-1] = child

# Best solution
best = max(pop, key=fitness)

print("Best Solution:", best)
print("Best Fitness:", fitness(best))


