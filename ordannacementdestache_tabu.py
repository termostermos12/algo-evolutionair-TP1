import random
def evaluate(solution, processing_times):
    m = max(solution) + 1  # nombre de machines
    machine_loads = [0] * m

    for task, machine in enumerate(solution):
        machine_loads[machine] += processing_times[task]

    return max(machine_loads)

def random_solution(n_tasks, n_machines):
    """
    Génère une solution aléatoire : chaque tâche est affectée à une machine
    """
    return [random.randint(0, n_machines - 1) for _ in range(n_tasks)]

def generate_all_neighbors(solution, n_machines):
    """
    Génère les voisins d'une solution en changeant la machine d'une tâche
    """
    neighbors = []
    for i in range(len(solution)):
        for m in range(n_machines):
            if m != solution[i]:
                new_sol = solution.copy()
                new_sol[i] = m
                neighbors.append(new_sol)
    return neighbors

def tabu_search(processing_times, n_machines=3, max_iter=100, max_tabu=10):
    """
    Implémente la recherche tabou pour minimiser le makespan
    """
    n_tasks = len(processing_times)
    current = random_solution(n_tasks, n_machines)
    best = current
    tabu_list = []

    for _ in range(max_iter):
        neighbors = generate_all_neighbors(current, n_machines)

        # Trouver le meilleur voisin (minimiser makespan)
        best_neighbor = min(neighbors, key=lambda sol: evaluate(sol, processing_times))

        # Si le voisin n'est pas tabou ou améliore la meilleure solution
        if best_neighbor not in tabu_list or evaluate(best_neighbor, processing_times) < evaluate(best, processing_times):
            current = best_neighbor
            tabu_list.append(current)

            # Maintenir la taille de la liste taboue
            if len(tabu_list) > max_tabu:
                tabu_list.pop(0)

        # Mettre à jour la meilleure solution globale
        if evaluate(current, processing_times) < evaluate(best, processing_times):
            best = current

    return best


if __name__ == "__main__":
    # Exemple : 10 tâches avec leurs temps de traitement
    processing_times = [2, 5, 7, 3, 4, 6, 8, 9, 1, 5]
    n_machines = 3

    best_solution = tabu_search(processing_times, n_machines)
    best_cost = evaluate(best_solution, processing_times)

    print("✅ Meilleure solution trouvée (Tabu Search):", best_solution)
    print("✅ Makespan minimal:", best_cost)
