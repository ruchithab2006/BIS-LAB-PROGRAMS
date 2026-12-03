
import random

def fitness(x):
    return x * x

def main():
    population_size = 10
    generations = 20
    mutation_rate = 0.1

    population = [random.randint(0, 31)
                  for _ in range(population_size)]

    for generation in range(generations):
        population.sort(key=fitness, reverse=True)

        new_population = population[:2]

        while len(new_population) < population_size:
            parent1 = random.choice(population[:5])
            parent2 = random.choice(population[:5])

            child = (parent1 + parent2) // 2

            if random.random() < mutation_rate:
                child = random.randint(0, 31)

            new_population.append(child)

        population = new_population

    best = max(population, key=fitness)

    print("Best Solution:", best)
    print("Maximum Fitness:", fitness(best))

if __name__ == "__main__":
    main()
