import random


def calculer_distance_totale(solution, matrice_distances):
    distance_totale = 0
    for i in range(len(solution) - 1):
        distance_totale += matrice_distances[solution[i]][solution[i + 1]]
    distance_totale += matrice_distances[solution[-1]][solution[0]]
    return distance_totale


def generer_population(nombre_individus, nombre_villes):
    population = []
    for _ in range(nombre_individus):
        individu = list(range(nombre_villes))
        random.shuffle(individu)
        population.append(individu)
    return population



def selection_roulette(population, fitnesses):
    total_fitness = sum(fitnesses)
    pick = random.uniform(0, total_fitness)
    current = 0
    for individu, fitness in zip(population, fitnesses):
        current += fitness
        if current > pick:
            return individu



def crossover(parent1, parent2, type="1point"):
    n = len(parent1)

    if type == "1point":
        point = random.randint(1, n - 2)
        child = parent1[:point] + [x for x in parent2 if x not in parent1[:point]]

    elif type == "2points":
        p1, p2 = sorted(random.sample(range(n), 2))
        segment = parent1[p1:p2]
        child = [x for x in parent2 if x not in segment]
        child[p1:p1] = segment

    elif type == "uniforme":
        # Create a mask deciding which parent's gene to take
        mask = [random.randint(0, 1) for _ in range(n)]
        child = [-1] * n  # placeholder with invalid values

        for i in range(n):
            if mask[i] == 1:
                child[i] = parent1[i]

        p2_index = 0
        for i in range(n):
            if child[i] == -1:
                while parent2[p2_index] in child:
                    p2_index += 1
                child[i] = parent2[p2_index]

    return child



def mutation(individu, taux_mutation):
    individu = individu[:]
    if random.random() < taux_mutation:
        i, j = random.sample(range(len(individu)), 2)
        individu[i], individu[j] = individu[j], individu[i]
    return individu



def algorithme_genetique(
    matrice_distances,
    taille_population=100,
    generations=500,
    taux_mutation=0.1,
    type_croisement="1point"
):
    nombre_villes = len(matrice_distances)
    population = generer_population(taille_population, nombre_villes)

    meilleure_solution = None
    meilleure_distance = float("inf")

    for generation in range(generations):

        fitnesses = []
        for individu in population:
            distance = calculer_distance_totale(individu, matrice_distances)
            fitnesses.append(1 / (distance + 1e-6))  # fitness = inverse of distance


        best_idx = fitnesses.index(max(fitnesses))
        if 1 / fitnesses[best_idx] < meilleure_distance:
            meilleure_solution = population[best_idx][:]
            meilleure_distance = 1 / fitnesses[best_idx]


        nouvelle_population = []
        while len(nouvelle_population) < taille_population:
            parent1 = selection_roulette(population, fitnesses)
            parent2 = selection_roulette(population, fitnesses)
            enfant = crossover(parent1, parent2, type_croisement)
            enfant = mutation(enfant, taux_mutation)
            nouvelle_population.append(enfant)

        population = nouvelle_population

    return meilleure_solution, meilleure_distance


matrice_distances = [
    [0, 2, 2, 7, 15, 2, 5, 7, 6, 5],
    [2, 0, 10, 4, 7, 3, 7, 15, 8, 2],
    [2, 10, 0, 1, 4, 3, 3, 4, 2, 3],
    [7, 4, 1, 0, 2, 15, 7, 7, 5, 4],
    [7, 10, 4, 2, 0, 7, 3, 2, 2, 7],
    [2, 3, 3, 7, 7, 0, 1, 7, 2, 10],
    [5, 7, 3, 7, 3, 1, 0, 2, 1, 3],
    [7, 7, 4, 7, 2, 7, 2, 0, 1, 10],
    [6, 8, 2, 5, 2, 2, 1, 1, 0, 15],
    [5, 2, 3, 4, 7, 10, 3, 10, 15, 0],
]


for croisement in ["1point", "2points", "uniforme"]:
    sol, dist = algorithme_genetique(
        matrice_distances,
        taille_population=100,
        generations=500,
        taux_mutation=0.1,
        type_croisement=croisement
    )
    print(f"\n--- Croisement {croisement} ---")
    print("Meilleure solution:", sol)
    print("Distance minimale:", dist)