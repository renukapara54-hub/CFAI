# ---------------------------------------------------------
# CO3 - Constraint Satisfaction Problem (CSP)
# Medical Diagnosis Reasoning Engine
# ERROR-FREE VERSION
# ---------------------------------------------------------

import random

# ---------------------------------------------------------
# Patient Information
# ---------------------------------------------------------

patient = {
    "symptoms": ["fever", "cough", "diabetes"],
    "allergies": ["penicillin"]
}

# ---------------------------------------------------------
# Disease Variables and Treatment Domains
# ---------------------------------------------------------

variables = {
    "Flu": ["Paracetamol", "Penicillin"],
    "COVID": ["Antiviral", "Oxygen Support"],
    "Diabetes": ["Insulin", "Sugar Control"]
}

# ---------------------------------------------------------
# Explainability Logs
# ---------------------------------------------------------

explanation_logs = []

# ---------------------------------------------------------
# Constraint Checking Function
# ---------------------------------------------------------

def is_valid_treatment(treatment):

    for allergy in patient["allergies"]:

        if treatment.lower() == allergy.lower():

            explanation_logs.append(
                f"Rejected {treatment} because patient is allergic."
            )

            return False

    return True

# ---------------------------------------------------------
# Forward Checking
# ---------------------------------------------------------

def forward_checking(domain):

    valid_domain = []

    for treatment in domain:

        if is_valid_treatment(treatment):

            valid_domain.append(treatment)

    return valid_domain

# ---------------------------------------------------------
# MRV Heuristic
# ---------------------------------------------------------

def select_variable_mrv(domains):

    smallest_variable = None
    smallest_size = float("inf")

    for variable in domains:

        size = len(domains[variable])

        if size < smallest_size:

            smallest_size = size
            smallest_variable = variable

    return smallest_variable

# ---------------------------------------------------------
# Degree Heuristic
# ---------------------------------------------------------

def degree_heuristic(domains):

    max_constraints = -1
    selected_variable = None

    for variable in domains:

        constraint_count = len(domains[variable])

        if constraint_count > max_constraints:

            max_constraints = constraint_count
            selected_variable = variable

    return selected_variable

# ---------------------------------------------------------
# LCV Heuristic
# ---------------------------------------------------------

def order_values_lcv(values):

    return sorted(values)

# ---------------------------------------------------------
# Backtracking Algorithm
# ---------------------------------------------------------

def backtracking(assignment, domains):

    # Base Condition

    if len(domains) == 0:

        return assignment

    # Select Variable using MRV

    variable = select_variable_mrv(domains)

    # Order Values using LCV

    ordered_values = order_values_lcv(domains[variable])

    for value in ordered_values:

        if is_valid_treatment(value):

            # Assign Value

            assignment[variable] = value

            explanation_logs.append(
                f"Assigned {value} to {variable}"
            )

            # Create Reduced Domains

            reduced_domains = {}

            for key in domains:

                if key != variable:

                    reduced_domains[key] = domains[key]

            # Recursive Call

            result = backtracking(
                assignment,
                reduced_domains
            )

            if result is not None:

                return result

            # Backtrack

            explanation_logs.append(
                f"Backtracking from {value}"
            )

            assignment.pop(variable)

    return None

# ---------------------------------------------------------
# Min-Conflicts Local Search
# ---------------------------------------------------------

def min_conflicts(domains, max_steps=50):

    current_assignment = {}

    # Random Initial Assignment

    for variable in domains:

        current_assignment[variable] = random.choice(
            domains[variable]
        )

    # Iterative Improvement

    for step in range(max_steps):

        conflicts = []

        for variable, value in current_assignment.items():

            if not is_valid_treatment(value):

                conflicts.append(variable)

        # No Conflicts

        if len(conflicts) == 0:

            return current_assignment

        # Pick Random Conflict Variable

        variable = random.choice(conflicts)

        valid_values = []

        for value in domains[variable]:

            if is_valid_treatment(value):

                valid_values.append(value)

        if len(valid_values) > 0:

            current_assignment[variable] = random.choice(
                valid_values
            )

    return current_assignment

# ---------------------------------------------------------
# Scheduling Example
# ---------------------------------------------------------

appointments = {
    "Patient_A": "10AM",
    "Patient_B": "11AM",
    "Patient_C": "12PM"
}

# ---------------------------------------------------------
# SAT Intuition
# ---------------------------------------------------------

def sat_check():

    fever = True
    cough = True

    # Logical Rule:
    # fever AND cough -> Flu

    if fever and cough:

        return "Possible Flu"

    return "No Disease Match"

# ---------------------------------------------------------
# Main Program
# ---------------------------------------------------------

print("========================================")
print("MEDICAL DIAGNOSIS REASONING ENGINE")
print("CO3 - CSP MODULE")
print("========================================")

# ---------------------------------------------------------
# Forward Checking
# ---------------------------------------------------------

print("\nForward Checking Results:\n")

filtered_domains = {}

for disease, treatments in variables.items():

    filtered = forward_checking(treatments)

    filtered_domains[disease] = filtered

    print(f"{disease} -> {filtered}")

# ---------------------------------------------------------
# MRV Heuristic
# ---------------------------------------------------------

print("\nMRV Selected Variable:")

mrv_variable = select_variable_mrv(filtered_domains)

print(mrv_variable)

# ---------------------------------------------------------
# Degree Heuristic
# ---------------------------------------------------------

print("\nDegree Heuristic Variable:")

degree_variable = degree_heuristic(filtered_domains)

print(degree_variable)

# ---------------------------------------------------------
# Backtracking Search
# ---------------------------------------------------------

print("\nBacktracking Solution:\n")

solution = backtracking({}, filtered_domains)

print(solution)

# ---------------------------------------------------------
# Min-Conflicts Search
# ---------------------------------------------------------

print("\nMin-Conflicts Solution:\n")

local_solution = min_conflicts(filtered_domains)

print(local_solution)

# ---------------------------------------------------------
# Scheduling Example
# ---------------------------------------------------------

print("\nScheduling:\n")

for patient_name, time_slot in appointments.items():

    print(f"{patient_name} -> {time_slot}")

# ---------------------------------------------------------
# SAT Logic Result
# ---------------------------------------------------------

print("\nSAT Logic Result:\n")

print(sat_check())

# ---------------------------------------------------------
# Explainability Logs
# ---------------------------------------------------------

print("\nExplainability Logs:\n")

for log in explanation_logs:

    print(log)

print("\n========================================")
print("CSP PROCESS COMPLETED")
print("========================================")