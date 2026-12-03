
import random
import math

def distance(a, b):
    return math.sqrt((a[0] - b[0]) ** 2 +
                     (a[1] - b[1]) ** 2)

def main():
    cities = [(0, 0), (1, 5), (5, 2), (6, 6), (8, 3)]
    n = len(cities)

    pheromone = [[1.0] * n for _ in range(n)]

    alpha = 1
    beta = 2
    rho = 0.5
    ants = 5
    iterations = 30

    best_route = None
    best_distance = float('inf')

    for _ in range(iterations):
        for ant in range(ants):
            route = [random.randint(0, n - 1)]

            while len(route) < n:
                current = route[-1]
                choices = [i for i in range(n)
                           if i not in route]

                weights = [
                    pheromone[current][j] ** alpha *
                    (1 / (distance(cities[current],
                                   cities[j]) + 0.001)) ** beta
                    for j in choices
                ]

                next_city = random.choices(
                    choices, weights=weights
                )[0]

                route.append(next_city)

            total_distance = sum(
                distance(cities[route[i]],
                         cities[route[(i + 1) % n]])
                for i in range(n)
            )

            if total_distance < best_distance:
                best_distance = total_distance
                best_route = route[:]

            for i in range(n):
                a = route[i]
                b = route[(i + 1) % n]
                pheromone[a][b] += 1 / total_distance
                pheromone[b][a] += 1 / total_distance

        for i in range(n):
            for j in range(n):
                pheromone[i][j] *= (1 - rho)

    print("Best Route:", best_route + [best_route[0]])
    print("Shortest Distance:", round(best_distance, 2))

if __name__ == "__main__":
    main()
