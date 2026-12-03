
import random

def fitness(x):
    return x * x

def main():
    wolves = 10
    iterations = 50

    population = [random.uniform(-10, 10)
                  for _ in range(wolves)]

    for t in range(iterations):
        population.sort(key=fitness)

        alpha = population[0]
        beta = population[1]
        delta = population[2]

        a = 2 - 2 * t / iterations
        new_population = []

        for x in population:
            positions = []

            for leader in [alpha, beta, delta]:
                r1 = random.random()
                r2 = random.random()

                A = 2 * a * r1 - a
                C = 2 * r2

                D = abs(C * leader - x)
                positions.append(leader - A * D)

            new_x = sum(positions) / 3
            new_x = max(-10, min(10, new_x))
            new_population.append(new_x)

        population = new_population

    best = min(population, key=fitness)

    print("Best Solution:", round(best, 4))
    print("Minimum Fitness:", round(fitness(best), 4))

if __name__ == "__main__":
    main()
