import random


def evaluate(solution, processing_times):
    """
    Calcule le makespan (temps de la machine la plus chargée)
    """
    m = max(solution) + 1  # nombre de machines
    machine_loads = [0] * m
    for task, machine in enumerate(solution):
        machine_loads[machine] += processing_times[task]
    return max(machine_loads)



def random_solution(n_tasks, n_machines):
    """
    Crée une solution aléatoire : chaque tâche est affectée à une machine
    """
    return [random.randint(0, n_machines - 1) for _ in range(n_tasks)]


def initialize_population(pop_size, n_tasks, n_machines):
    return [random_solution(n_tasks, n_machines) for _ in range(pop_size)]


def selection(population, processing_times, k=3):
    """
    Sélectionne un individu par tournoi (k individus au hasard)
    """
    selected = random.sample(population, k)
    selected.sort(key=lambda sol: evaluate(sol, processing_times))
    return selected[0]



def crossover_one_point(parent1, parent2):
    point = random.randint(1, len(parent1) - 2)
    child1 = parent1[:point] + parent2[point:]
    child2 = parent2[:point] + parent1[point:]
    return child1, child2


def crossover_two_points(parent1, parent2):
    p1, p2 = sorted(random.sample(range(len(parent1)), 2))
    child1 = parent1[:p1] + parent2[p1:p2] + parent1[p2:]
    child2 = parent2[:p1] + parent1[p1:p2] + parent2[p2:]
    return child1, child2


def crossover_uniform(parent1, parent2):
    child1, child2 = [], []
    for g1, g2 in zip(parent1, parent2):
        if random.random() < 0.5:
            child1.append(g1)
            child2.append(g2)
        else:
            child1.append(g2)
            child2.append(g1)
    return child1, child2



def mutate(solution, n_machines, mutation_rate=0.1):
    """
    Change la machine assignée à une tâche avec une certaine probabilité
    """
    for i in range(len(solution)):
        if random.random() < mutation_rate:
            solution[i] = random.randint(0, n_machines - 1)
    return solution



def genetic_algorithm(processing_times, n_machines=3, pop_size=30, generations=100, crossover_type="one_point"):
    n_tasks = len(processing_times)
    population = initialize_population(pop_size, n_tasks, n_machines)

    for gen in range(generations):
        new_population = []

        while len(new_population) < pop_size:
            # Sélection des parents
            parent1 = selection(population, processing_times)
            parent2 = selection(population, processing_times)

            # Choix du croisement
            if crossover_type == "one_point":
                child1, child2 = crossover_one_point(parent1, parent2)
            elif crossover_type == "two_points":
                child1, child2 = crossover_two_points(parent1, parent2)
            elif crossover_type == "uniform":
                child1, child2 = crossover_uniform(parent1, parent2)
            else:
                raise ValueError("Type de croisement inconnu")

            # Mutation
            child1 = mutate(child1, n_machines)
            child2 = mutate(child2, n_machines)

            new_population.extend([child1, child2])

        # Mise à jour de la population (on garde les meilleurs)
        population = sorted(new_population, key=lambda sol: evaluate(sol, processing_times))[:pop_size]

    best_solution = min(population, key=lambda sol: evaluate(sol, processing_times))
    return best_solution



if __name__ == "__main__":
    processing_times = [2, 5, 7, 3, 4, 6, 8, 9, 1, 5]
    n_machines = 3

    for crossover_type in ["one_point", "two_points", "uniform"]:
        best_solution = genetic_algorithm(
            processing_times,
            n_machines=n_machines,
            pop_size=30,
            generations=100,
            crossover_type=crossover_type
        )
        best_cost = evaluate(best_solution, processing_times)

        print(f"\n✅ Méthode de croisement : {crossover_type.replace('_', ' ').title()}")
        print("→ Meilleure solution trouvée :", best_solution)
        print("→ Makespan minimal :", best_cost)
