import random

# ==================== CONSTANTS ====================
POP_SIZE = 6
GENE_LENGTH = 6
GENERATIONS = 15
MUTATION_RATE = 0.1
ELITISM_COUNT = 2
CROSSOVER_TYPE = "single"  # "single" or "two_point"
MIN_VAL = 0
MAX_VAL = 25

# ==================== FITNESS (STUB) ====================
def evaluate_fitness(chromosome):
    # TODO: Implement problem-specific fitness calculation
    return sum(chromosome)

# ==================== INITIAL POPULATION ====================
def generate_random_chromosome():
    return [random.randint(MIN_VAL, MAX_VAL) for _ in range(GENE_LENGTH)]

# ==================== SELECTION ====================
def select_parents(population):
    p1 = random.choice(population)
    p2 = random.choice(population)
    return p1, p2

# ==================== CROSSOVER ====================
def single_point_crossover(parent1, parent2):
    point = random.randint(1, len(parent1) - 1)
    child1 = parent1[:point] + parent2[point:]
    child2 = parent2[:point] + parent1[point:]
    return child1, child2

def two_point_crossover(parent1, parent2):
    n = len(parent1)
    pt1 = random.randint(0, n - 2)
    pt2 = random.randint(pt1 + 1, n - 1)
    child1 = parent1[:pt1] + parent2[pt1:pt2] + parent1[pt2:]
    child2 = parent2[:pt1] + parent1[pt1:pt2] + parent2[pt2:]
    return child1, child2

# ==================== MUTATION ====================
def mutate(chromosome):
    mutated = list(chromosome)
    if random.random() < MUTATION_RATE:
        idx = random.randint(0, len(mutated) - 1)
        mutated[idx] = random.randint(MIN_VAL, MAX_VAL)
    return mutated

# ==================== MAIN GA LOOP ====================
def run_genetic_algorithm(initial_population):
    population = list(initial_population)
    best_chromosome = None
    best_fitness = float('-inf')

    for gen in range(1, GENERATIONS + 1):
        # 1. Evaluate fitness
        evaluated = []
        for chrom in population:
            fit = evaluate_fitness(chrom)
            evaluated.append((fit, chrom))

        evaluated.sort(key=lambda x: x[0], reverse=True)

        if evaluated[0][0] > best_fitness:
            best_fitness = evaluated[0][0]
            best_chromosome = evaluated[0][1]

        # 2. Elitism
        new_population = [evaluated[i][1] for i in range(ELITISM_COUNT)]

        # 3. Crossover & Mutation
        while len(new_population) < POP_SIZE:
            p1, p2 = select_parents(population)

            if CROSSOVER_TYPE == "single":
                c1, c2 = single_point_crossover(p1, p2)
            else:
                c1, c2 = two_point_crossover(p1, p2)

            c1 = mutate(c1)
            c2 = mutate(c2)

            new_population.append(c1)
            if len(new_population) < POP_SIZE:
                new_population.append(c2)

        population = new_population

    return best_fitness, best_chromosome

# ==================== MAIN RUNNER ====================

if __name__ == "__main__":
    initial_pop = [generate_random_chromosome() for _ in range(POP_SIZE)]
    best_score, best_solution = run_genetic_algorithm(initial_pop)
    print("Best Fitness:", best_score)
    print("Best Solution:", best_solution)