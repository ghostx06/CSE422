import random
import math

BLOCKS = [
    {"name": "ALU", "w": 5, "h": 5},
    {"name": "Cache", "w": 7, "h": 4},
    {"name": "Control Unit", "w": 4, "h": 4},
    {"name": "Register File", "w": 6, "h": 6},
    {"name": "Decoder", "w": 5, "h": 3},
    {"name": "Floating Unit", "w": 5, "h": 5}
]

CONNECTIONS = [
    (3, 0),
    (2, 0),
    (0, 1),
    (3, 5),
    (1, 4),
    (4, 5)
]

GRID_SIZE = 25
ALPHA = 1000
BETA = 2
GAMMA = 1

def create_random_chromosome():
    chromosome = []
    for block in BLOCKS:
        max_x = GRID_SIZE - block["w"]
        max_y = GRID_SIZE - block["h"]
        x = random.randint(0, max_x)
        y = random.randint(0, max_y)
        chromosome.append((x, y))
    return chromosome

def count_overlaps(chromosome):
    overlaps = 0
    num_blocks = len(BLOCKS)
    for i in range(num_blocks):
        for j in range(i + 1, num_blocks):
            x1, y1 = chromosome[i]
            w1, h1 = BLOCKS[i]["w"], BLOCKS[i]["h"]
            x2, y2 = chromosome[j]
            w2, h2 = BLOCKS[j]["w"], BLOCKS[j]["h"]
            
            no_overlap = (x1 + w1 <= x2 or x2 + w2 <= x1 or y1 + h1 <= y2 or y2 + h2 <= y1)
            if not no_overlap:
                overlaps += 1
    return overlaps

def calculate_wiring_distance(chromosome):
    total_distance = 0.0
    for idx1, idx2 in CONNECTIONS:
        x1, y1 = chromosome[idx1]
        w1, h1 = BLOCKS[idx1]["w"], BLOCKS[idx1]["h"]
        cx1, cy1 = x1 + w1 / 2.0, y1 + h1 / 2.0
        
        x2, y2 = chromosome[idx2]
        w2, h2 = BLOCKS[idx2]["w"], BLOCKS[idx2]["h"]
        cx2, cy2 = x2 + w2 / 2.0, y2 + h2 / 2.0
        
        dist = math.sqrt((cx1 - cx2)**2 + (cy1 - cy2)**2)
        total_distance += dist
    return total_distance

def calculate_bounding_area(chromosome):
    x_min = min(chromosome[i][0] for i in range(len(BLOCKS)))
    x_max = max(chromosome[i][0] + BLOCKS[i]["w"] for i in range(len(BLOCKS)))
    y_min = min(chromosome[i][1] for i in range(len(BLOCKS)))
    y_max = max(chromosome[i][1] + BLOCKS[i]["h"] for i in range(len(BLOCKS)))
    
    return (x_max - x_min) * (y_max - y_min)

def evaluate_fitness(chromosome):
    overlaps = count_overlaps(chromosome)
    wiring = calculate_wiring_distance(chromosome)
    bounding_area = calculate_bounding_area(chromosome)
    
    fitness = - (ALPHA * overlaps + BETA * wiring + GAMMA * bounding_area)
    return fitness, overlaps, wiring, bounding_area

def single_point_crossover(parent1, parent2):
    split = random.randint(1, len(parent1) - 1)
    child1 = parent1[:split] + parent2[split:]
    child2 = parent2[:split] + parent1[split:]
    return child1, child2

def two_point_crossover(parent1, parent2):
    length = len(parent1)
    pt1 = random.randint(0, length - 2)
    pt2 = random.randint(pt1 + 1, length - 1)
    
    child1 = parent1[:pt1] + parent2[pt1:pt2] + parent1[pt2:]
    child2 = parent2[:pt1] + parent1[pt1:pt2] + parent2[pt2:]
    return child1, child2

def mutate(chromosome, mutation_rate=0.1):
    mutated = list(chromosome)
    if random.random() < mutation_rate:
        idx = random.randint(0, len(BLOCKS) - 1)
        max_x = GRID_SIZE - BLOCKS[idx]["w"]
        max_y = GRID_SIZE - BLOCKS[idx]["h"]
        mutated[idx] = (random.randint(0, max_x), random.randint(0, max_y))
    return mutated

def run_genetic_algorithm(population, max_generations=15, crossover_type="single", elitism_count=2):
    pop_size = len(population)
    current_pop = list(population)
    
    best_overall_chromosome = None
    best_overall_fitness = float('-inf')
    best_details = None

    for gen in range(1, max_generations + 1):
        evaluated = []
        for chrom in current_pop:
            fit, overlaps, wiring, area = evaluate_fitness(chrom)
            evaluated.append((fit, overlaps, wiring, area, chrom))
            
            if fit > best_overall_fitness:
                best_overall_fitness = fit
                best_overall_chromosome = chrom
                best_details = (overlaps, wiring, area)
                
        evaluated.sort(key=lambda x: x[0], reverse=True)
        
        new_pop = [evaluated[i][4] for i in range(elitism_count)]
        
        while len(new_pop) < pop_size:
            p1 = random.choice(current_pop)
            p2 = random.choice(current_pop)
            
            if crossover_type == "single":
                c1, c2 = single_point_crossover(p1, p2)
            else:
                c1, c2 = two_point_crossover(p1, p2)
                
            c1 = mutate(c1)
            c2 = mutate(c2)
            
            new_pop.append(c1)
            if len(new_pop) < pop_size:
                new_pop.append(c2)
                
        current_pop = new_pop
        
    return best_overall_fitness, best_details, best_overall_chromosome

def main():
    sample_population = [
        [(9,3), (12,15), (13,16), (1,13), (4,15), (9,6)],
        [(8,0), (7,12), (4,11), (1,13), (14,10), (9,11)],
        [(6,5), (12,9), (9,7), (8,6), (2,7), (3,1)],
        [(3,11), (11,12), (14,11), (6,10), (3,11), (3,0)],
        [(10,12), (8,16), (10,4), (13,6), (6,0), (3,7)],
        [(0,2), (0,0), (14,12), (4,5), (12,4), (3,10)]
    ]
    
    best_fit1, details1, best_chrom1 = run_genetic_algorithm(
        sample_population, max_generations=15, crossover_type="single"
    )
    print(round(best_fit1, 2))
    print(round(details1[1], 2), details1[2], details1[0])
    for i, b in enumerate(BLOCKS):
        print(b['name'], best_chrom1[i])

if __name__ == "__main__":
    main()
