import random

POP_SIZE = 
GENE_LENGTH = 
GENERATIONS = 
MUTATION_RATE = 
ELITISM_COUNT = 
MIN_VAL = 
MAX_VAL = 

def generate_random_chromosome():
    return [random.randint(MIN_VAL, MAX_VAL) for _ in range(GENE_LENGTH)]

def evaluate_fitness(chromosome):
    return None

def select_parents(population):
    p1 = random.choice(population)
    p2 = random.choice(population)
    return p1, p2

def single_point_crossover(p1, p2):
    point = random.randint(1, len(p1)-1)
    c1 = p1[:point] + p2[point:]
    c2 = p2[:point] + p1[point:]
    return c1,c2

def mutate(chromosome):
    mutated = list(chromosome)
    if random.random() < MUTATION_RATE:
        idx = random.randint(0, len(mutated) - 1)
        mutated[idx] = random.randint(MIN_VAL, MAX_VAL)
    return mutated

def genetic_algo(init_pop):
    population = list(init_pop)
    best_chromosome = None
    best_fitness = float('-inf')
    for gen in range(1, GENERATIONS + 1):
        #fitness
        evaluated = []
        for chrom in population:
            fit = evaluate_fitness(chrom)
            evaluated.append((fit, chrom))

        evaluated.sort(key=lambda x:x[0], reverse = True)
        if evaluated[0][0] > best_fitness:
            best_fitness = evaluated[0][0]
            best_chromosome = evaluated[0][1]

        # elitism
        new_population = [evaluated[i][1] for i in range(ELITISM_COUNT)]

        #crossover and mutation
        while len(new_population) < POP_SIZE:
            p1, p2 = select_parents(population)
            c1, c2 = single_point_crossover(p1,p2)
            c1 = mutate(c1)
            c2 = mutate(c2)

            new_population.append(c1)
            if len(new_population) < POP_SIZE:
                new_population.append(c2)

        population = new_population

    return best_fitness, best_chromosome


if __name__ == "__main__":
    initial_pop = [generate_random_chromosome() for _ in range(POP_SIZE)]
    best_score, best_solution = genetic_algo(initial_pop)
    print("Best Fitness:", best_score)
    print("Best Solution:", best_solution)