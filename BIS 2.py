
import random

def fitness(x):
    return x * x

def main():
    particles = 10
    iterations = 50

    positions = [random.uniform(-10, 10)
                 for _ in range(particles)]
    velocities = [0.0] * particles

    pbest = positions.copy()
    gbest = min(pbest, key=fitness)

    for _ in range(iterations):
        for i in range(particles):
            r1 = random.random()
            r2 = random.random()

            velocities[i] = (
                0.5 * velocities[i]
                + 1.5 * r1 * (pbest[i] - positions[i])
                + 1.5 * r2 * (gbest - positions[i])
            )

            positions[i] += velocities[i]

            if fitness(positions[i]) < fitness(pbest[i]):
                pbest[i] = positions[i]

        gbest = min(pbest, key=fitness)

    print("Best Position:", round(gbest, 4))
    print("Minimum Fitness:", round(fitness(gbest), 4))

if __name__ == "__main__":
    main()
