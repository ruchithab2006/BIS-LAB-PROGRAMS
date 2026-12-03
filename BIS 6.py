
import random

def fitness(x):
    return x * x

def main():
    cells = 10
    iterations = 50

    population = [random.uniform(-10, 10)
                  for _ in range(cells)]

    for _ in range(iterations):
        new_population = population.copy()

        for i in range(cells):
            left = population[(i - 1) % cells]
            right = population[(i + 1) % cells]

            best = min([left, population[i], right],
                       key=fitness)

            new_population[i] = (
                best + random.uniform(-0.5, 0.5)
            )

        population = new_population

    best = min(population, key=fitness)

    print("Best Solution:", round(best, 4))
    print("Minimum Fitness:", round(fitness(best), 4))

if __name__ == "__main__":
    main()
