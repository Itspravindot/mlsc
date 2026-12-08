
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Function
def f(x):
    return x**2 - 4*x + 4

# First derivative
def df(x):
    return 2*x - 4

# Second derivative
def ddf(x):
    return 2

# Initial value
x = 10

# Store iterations
iterations = []
values = []

# Newton's Method
for i in range(10):
    iterations.append(x)
    values.append(f(x))
    x = x - df(x) / ddf(x)

# Minimum value
print("Minimum value of x:", x)
print("Minimum value of function:", f(x))

# Function data
X = np.linspace(-2, 10, 100)
Y = f(X)

# 1. Line Plot
plt.plot(X, Y)
plt.xlabel("X")
plt.ylabel("f(X)")
plt.title("Newton Line Plot")
plt.grid()
plt.show()

# 2. Scatter Plot
plt.scatter(iterations, values, color="red")
plt.xlabel("X")
plt.ylabel("Function Value")
plt.title("Newton Scatter Plot")
plt.grid()
plt.show()

# 3. Heatmap
heat_data = np.array(values).reshape(-1, 1)

sns.heatmap(heat_data, annot=True, cmap="coolwarm")
plt.title("Newton Heatmap")
plt.xlabel("Function Value")
plt.ylabel("Iteration")
plt.show()

# 4. Bar Plot
plt.bar(range(len(values)), values)
plt.xlabel("Iteration")
plt.ylabel("Function Value")
plt.title("Newton Bar Plot")
plt.show()



import random
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# Fitness function
def fitness(x):
    return x*x

# Initial population
pop = [2, 5, 8, 10, 15]

# Store fitness
best_fitness = []
avg_fitness = []

# Genetic Algorithm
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

    # Store fitness
    best_fitness.append(max(fitness(x) for x in pop))
    avg_fitness.append(
        sum(fitness(x) for x in pop) / len(pop)
    )

# Best solution
best = max(pop, key=fitness)

print("Best Solution:", best)
print("Best Fitness:", fitness(best))

# 1. Line Plot
plt.plot(best_fitness, marker="o", label="Best Fitness")
plt.plot(avg_fitness, marker="s", label="Average Fitness")
plt.xlabel("Generation")
plt.ylabel("Fitness")
plt.title("Genetic Algorithm Line Plot")
plt.legend()
plt.grid()
plt.show()

# 2. Scatter Plot
plt.scatter(range(1, 11), best_fitness, color="red")
plt.xlabel("Generation")
plt.ylabel("Best Fitness")
plt.title("Genetic Algorithm Scatter Plot")
plt.show()

# 3. Heatmap
heat_data = np.array(best_fitness).reshape(-1, 1)

sns.heatmap(heat_data, annot=True, cmap="coolwarm")
plt.xlabel("Fitness")
plt.ylabel("Generation")
plt.title("Genetic Algorithm Heatmap")
plt.show()

# 4. Bar Plot
plt.bar(pop, [fitness(x) for x in pop])
plt.xlabel("Population")
plt.ylabel("Fitness")
plt.title("Genetic Algorithm Bar Plot")
plt.show()
