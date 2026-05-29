# ---------------------------------------------------
# CO2 - Search Algorithms Integrated System
# Medical Diagnosis Reasoning Engine
# ---------------------------------------------------

from collections import deque
import heapq
import time

# ---------------------------------------------------
# Disease Database
# ---------------------------------------------------

DISEASE_DATABASE = {

    "Flu": {
        "symptoms": ["fever", "cough", "body_pain"],
        "cost": 2
    },

    "COVID": {
        "symptoms": ["fever", "cough", "loss_of_smell"],
        "cost": 1
    },

    "Asthma": {
        "symptoms": ["shortness_of_breath", "chest_tightness"],
        "cost": 4
    },

    "Migraine": {
        "symptoms": ["headache", "nausea"],
        "cost": 3
    }
}

# ---------------------------------------------------
# Patient Symptoms
# ---------------------------------------------------

PATIENT_SYMPTOMS = [
    "fever",
    "cough"
]

# ---------------------------------------------------
# Heuristic Function
# h(n) = Number of unmatched symptoms
# ---------------------------------------------------

def heuristic(patient_symptoms, disease_symptoms):

    unmatched = 0

    for symptom in disease_symptoms:

        if symptom not in patient_symptoms:
            unmatched += 1

    return unmatched

# ---------------------------------------------------
# BFS Search
# ---------------------------------------------------

def bfs_search():

    print("\n==============================")
    print("BREADTH FIRST SEARCH (BFS)")
    print("==============================")

    start_time = time.time()

    queue = deque(DISEASE_DATABASE.keys())

    visited = set()

    node_expansions = 0

    while queue:

        disease = queue.popleft()

        if disease not in visited:

            visited.add(disease)

            node_expansions += 1

            print(f"Visited: {disease}")

    end_time = time.time()

    print(f"\nNode Expansions: {node_expansions}")
    print(f"Runtime: {end_time - start_time:.6f} seconds")

# ---------------------------------------------------
# DFS Search
# ---------------------------------------------------

def dfs_recursive(diseases, visited, node_expansions):

    if not diseases:
        return node_expansions

    disease = diseases.pop()

    if disease not in visited:

        visited.add(disease)

        node_expansions += 1

        print(f"Visited: {disease}")

    return dfs_recursive(
        diseases,
        visited,
        node_expansions
    )

def dfs_search():

    print("\n==============================")
    print("DEPTH FIRST SEARCH (DFS)")
    print("==============================")

    start_time = time.time()

    diseases = list(DISEASE_DATABASE.keys())

    visited = set()

    node_expansions = dfs_recursive(
        diseases,
        visited,
        0
    )

    end_time = time.time()

    print(f"\nNode Expansions: {node_expansions}")
    print(f"Runtime: {end_time - start_time:.6f} seconds")

# ---------------------------------------------------
# Uniform Cost Search (UCS)
# ---------------------------------------------------

def ucs_search():

    print("\n==============================")
    print("UNIFORM COST SEARCH (UCS)")
    print("==============================")

    start_time = time.time()

    priority_queue = []

    visited = set()

    node_expansions = 0

    # Open Set
    for disease, info in DISEASE_DATABASE.items():

        heapq.heappush(
            priority_queue,
            (info["cost"], disease)
        )

    while priority_queue:

        cost, disease = heapq.heappop(priority_queue)

        # Closed Set
        if disease not in visited:

            visited.add(disease)

            node_expansions += 1

            print(
                f"Visited: {disease} | "
                f"Cost: {cost}"
            )

    end_time = time.time()

    print(f"\nNode Expansions: {node_expansions}")
    print(f"Runtime: {end_time - start_time:.6f} seconds")

# ---------------------------------------------------
# Greedy Best First Search
# ---------------------------------------------------

def greedy_search():

    print("\n==============================")
    print("GREEDY BEST FIRST SEARCH")
    print("==============================")

    start_time = time.time()

    priority_queue = []

    visited = set()

    node_expansions = 0

    for disease, info in DISEASE_DATABASE.items():

        h = heuristic(
            PATIENT_SYMPTOMS,
            info["symptoms"]
        )

        heapq.heappush(
            priority_queue,
            (h, disease)
        )

    while priority_queue:

        h, disease = heapq.heappop(priority_queue)

        if disease not in visited:

            visited.add(disease)

            node_expansions += 1

            print(
                f"Visited: {disease} | "
                f"Heuristic: {h}"
            )

    end_time = time.time()

    print(f"\nNode Expansions: {node_expansions}")
    print(f"Runtime: {end_time - start_time:.6f} seconds")

# ---------------------------------------------------
# A* Search Algorithm
# ---------------------------------------------------

def a_star_search():

    print("\n==============================")
    print("A* SEARCH")
    print("==============================")

    start_time = time.time()

    open_set = []

    closed_set = set()

    node_expansions = 0

    tie_breaker = 0

    for disease, info in DISEASE_DATABASE.items():

        g = info["cost"]

        h = heuristic(
            PATIENT_SYMPTOMS,
            info["symptoms"]
        )

        f = g + h

        # Tie-breaking strategy
        heapq.heappush(
            open_set,
            (f, tie_breaker, disease)
        )

        tie_breaker += 1

    while open_set:

        f, _, disease = heapq.heappop(open_set)

        if disease not in closed_set:

            closed_set.add(disease)

            node_expansions += 1

            print(
                f"Visited: {disease} | "
                f"f(n): {f}"
            )

    end_time = time.time()

    print(f"\nNode Expansions: {node_expansions}")
    print(f"Runtime: {end_time - start_time:.6f} seconds")

# ---------------------------------------------------
# Main Program
# ---------------------------------------------------

print("\n========================================")
print("MEDICAL DIAGNOSIS REASONING ENGINE")
print("CO2 - SEARCH ALGORITHMS")
print("========================================")

print("\nPatient Symptoms:")
print(PATIENT_SYMPTOMS)

# Execute All Algorithms

bfs_search()

dfs_search()

ucs_search()

greedy_search()

a_star_search()

print("\n========================================")
print("SEARCH COMPLETED")
print("========================================")