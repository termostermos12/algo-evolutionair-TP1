import random
import math
def evaluate(solution, processing_times):
    m = max(solution) + 1  # nombre de machines
    machine_loads = [0] * m
    for task, machine in enumerate(solution):
        machine_loads[machine] += processing_times[task]
    return max(machine_loads)
def random_solution(n_tasks, n_machines):

    return [random.randint(0, n_machines - 1) for _ in range(n_tasks)]
def generate_neighbor(solution, n_machines):

    neighbor = solution.copy()
    i = random.randint(0, len(solution) - 1)
    new_machine = random.randint(0, n_machines - 1)
    while new_machine == neighbor[i]:
        new_machine = random.randint(0, n_machines - 1)
    neighbor[i] = new_machine
    return neighbor
def simulated_annealing(processing_times, n_machines=3, initial_temp=100, alpha=0.95, min_temp=0.1, max_iter=1000):

    n_tasks = len(processing_times)
    current = random_solution(n_tasks, n_machines)
    best = current
    T = initial_temp  # température initiale

    while T > min_temp:
        for _ in range(max_iter):
            neighbor = generate_neighbor(current, n_machines)
            current_cost = evaluate(current, processing_times)
            neighbor_cost = evaluate(neighbor, processing_times)
            delta = neighbor_cost - current_cost

            # Accepter une solution moins bonne avec une probabilité exp(-delta / T)
            if delta < 0 or random.random() < math.exp(-delta / T):
                current = neighbor

            # Mettre à jour la meilleure solution globale
            if evaluate(current, processing_times) < evaluate(best, processing_times):
                best = current

        # Refroidissement (réduction de la température)
        T *= alpha

    return best


if __name__ == "__main__":
    # Exemple de 10 tâches avec leurs temps de traitement
    processing_times = [2, 5, 7, 3, 4, 6, 8, 9, 1, 5]
    n_machines = 3

    best_solution = simulated_annealing(processing_times, n_machines)
    best_cost = evaluate(best_solution, processing_times)

    print("✅ Meilleure solution trouvée (Recuit Simulé):", best_solution)
    print("✅ Makespan minimal:", best_cost)
