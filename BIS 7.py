
import random

def fitness(genes):
    x = int("".join(map(str, genes)), 2)
    return x * x

def main():
    population_size = 10
    generations = 20
    mutation_rate = 0.1
    gene_length = 5

    population = [
        [random.randint(0, 1) for _ in range(gene_length)]
        for _ in range(population_size)
    ]

    for _ in range(generations):
        population.sort(key=fitness, reverse=True)

        new_population = population[:2]

        while len(new_population) < population_size:
            parent1 = random.choice(population[:5])
            parent2 = random.choice(population[:5])

            point = random.randint(1, gene_length - 1)

            child = parent1[:point] + parent2[point:]

            for i in range(gene_length):
                if random.random() < mutation_rate:
                    child[i] = 1 - child[i]

            new_population.append(child)

        population = new_population

    best = max(population, key=fitness)

    print("Best Genes:", best)
    print("Maximum Fitness:", fitness(best))

if __name__ == "__main__":
    main()
