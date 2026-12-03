
import random

def fitness(x):
    return x * x

def main():
    nests = 10
    iterations = 50
    pa = 0.25

    population = [random.uniform(-10, 10)
                  for _ in range(nests)]

    for _ in range(iterations):
        new_solution = random.choice(population) + random.uniform(-1, 1)
        new_solution = max(-10, min(10, new_solution))

        old = random.randrange(nests)

        if fitness(new_solution) < fitness(population[old]):
            population[old] = new_solution

        population.sort(key=fitness)

        for i in range(int(pa * nests)):
            population[-(i + 1)] = random.uniform(-10, 10)

    best = min(population, key=fitness)

    print("Best Solution:", round(best, 4))
    print("Minimum Fitness:", round(fitness(best), 4))

if __name__ == "__main__":
    main()
