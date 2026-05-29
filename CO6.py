# ---------------------------------------------------------
# CO6 - Hybrid AI System
# Medical Diagnosis Reasoning Engine
# 100% WORKING VERSION
# ---------------------------------------------------------

import heapq
import random

# ---------------------------------------------------------
# Patient Information
# ---------------------------------------------------------

patient = {

    "symptoms": [
        "fever",
        "cough",
        "loss_of_smell"
    ],

    "allergies": [
        "penicillin"
    ]
}

# ---------------------------------------------------------
# Disease Database
# ---------------------------------------------------------

diseases = {

    "Flu": {
        "symptoms": [
            "fever",
            "cough"
        ],

        "probability": 0.60,

        "treatments": [
            "Paracetamol",
            "Penicillin"
        ],

        "cost": 3
    },

    "COVID": {
        "symptoms": [
            "fever",
            "cough",
            "loss_of_smell"
        ],

        "probability": 0.90,

        "treatments": [
            "Antiviral",
            "Oxygen Support"
        ],

        "cost": 1
    },

    "Asthma": {
        "symptoms": [
            "shortness_of_breath"
        ],

        "probability": 0.30,

        "treatments": [
            "Inhaler"
        ],

        "cost": 4
    }
}

# ---------------------------------------------------------
# Explainability Logs
# ---------------------------------------------------------

logs = []

# ---------------------------------------------------------
# HEURISTIC FUNCTION
# CO2 - Search + Heuristic
# ---------------------------------------------------------

def heuristic(patient_symptoms,
              disease_symptoms):

    unmatched = 0

    for symptom in disease_symptoms:

        if symptom not in patient_symptoms:

            unmatched += 1

    return unmatched

# ---------------------------------------------------------
# A* SEARCH
# CO2 - Search Algorithms
# ---------------------------------------------------------

def a_star_search():

    print("\nA* SEARCH RESULTS:\n")

    priority_queue = []

    for disease, info in diseases.items():

        g = info["cost"]

        h = heuristic(
            patient["symptoms"],
            info["symptoms"]
        )

        f = g + h

        heapq.heappush(
            priority_queue,
            (f, disease)
        )

    results = []

    while priority_queue:

        score, disease = heapq.heappop(
            priority_queue
        )

        print(
            f"{disease} -> "
            f"f(n) = {score}"
        )

        results.append(disease)

    return results

# ---------------------------------------------------------
# CSP CONSTRAINT CHECKING
# CO3 - Constraint Satisfaction
# ---------------------------------------------------------

def valid_treatment(treatment):

    for allergy in patient["allergies"]:

        if treatment.lower() == allergy.lower():

            logs.append(
                f"Rejected {treatment} "
                f"because patient has allergy."
            )

            return False

    return True

# ---------------------------------------------------------
# FORWARD CHECKING
# ---------------------------------------------------------

def forward_checking():

    print("\nFORWARD CHECKING:\n")

    valid_treatments = {}

    for disease, info in diseases.items():

        filtered = []

        for treatment in info["treatments"]:

            if valid_treatment(treatment):

                filtered.append(treatment)

        valid_treatments[disease] = filtered

        print(
            f"{disease} -> "
            f"{filtered}"
        )

    return valid_treatments

# ---------------------------------------------------------
# BAYESIAN REASONING
# CO5 - Probability
# ---------------------------------------------------------

def bayesian_reasoning():

    print("\nBAYESIAN PROBABILITIES:\n")

    probabilities = {}

    for disease, info in diseases.items():

        prior = info["probability"]

        matched = 0

        total = len(info["symptoms"])

        for symptom in info["symptoms"]:

            if symptom in patient["symptoms"]:

                matched += 1

        likelihood = matched / total

        posterior = prior * likelihood

        probabilities[disease] = posterior

        print(
            f"{disease} -> "
            f"{posterior:.2f}"
        )

    return probabilities

# ---------------------------------------------------------
# UTILITY FUNCTION
# CO4 - Decision Making
# ---------------------------------------------------------

def utility_function(probability,
                     treatment_count):

    utility = (
        probability * 100
        - treatment_count * 5
    )

    return utility

# ---------------------------------------------------------
# DECISION MAKING
# ---------------------------------------------------------

def select_best_decision(probabilities,
                         treatments):

    print("\nDECISION MAKING:\n")

    best_disease = None

    best_utility = -999

    for disease in probabilities:

        utility = utility_function(
            probabilities[disease],
            len(treatments[disease])
        )

        print(
            f"{disease} -> "
            f"Utility = {utility:.2f}"
        )

        if utility > best_utility:

            best_utility = utility
            best_disease = disease

    return best_disease

# ---------------------------------------------------------
# EXPLAINABILITY
# CO6 - Explainable AI
# ---------------------------------------------------------

def explain_result(final_disease,
                   treatments):

    print("\nEXPLAINABILITY:\n")

    print(
        f"Selected Disease: "
        f"{final_disease}"
    )

    print("\nReasoning:")

    disease_symptoms = (
        diseases[final_disease]["symptoms"]
    )

    for symptom in disease_symptoms:

        if symptom in patient["symptoms"]:

            print(
                f"Matched Symptom: "
                f"{symptom}"
            )

    print("\nValid Treatments:")

    for treatment in treatments[final_disease]:

        print(treatment)

    print("\nReasoning Logs:")

    for log in logs:

        print(log)

# ---------------------------------------------------------
# FAILURE ANALYSIS
# ---------------------------------------------------------

def failure_analysis():

    print("\nFAILURE ANALYSIS:\n")

    print(
        "- Limited disease database"
    )

    print(
        "- Simplified probability model"
    )

    print(
        "- No real hospital dataset"
    )

# ---------------------------------------------------------
# ETHICS & LIMITATIONS
# ---------------------------------------------------------

def ethics_and_limitations():

    print("\nETHICS & LIMITATIONS:\n")

    print(
        "- AI predictions may be biased"
    )

    print(
        "- Uncertainty may affect diagnosis"
    )

    print(
        "- Not suitable for real clinical use"
    )

# ---------------------------------------------------------
# MAIN PROGRAM
# ---------------------------------------------------------

print("========================================")
print("MEDICAL DIAGNOSIS REASONING ENGINE")
print("CO6 - HYBRID AI SYSTEM")
print("========================================")

# ---------------------------------------------------------
# CO2 - Search
# ---------------------------------------------------------

search_results = a_star_search()

# ---------------------------------------------------------
# CO3 - CSP
# ---------------------------------------------------------

filtered_treatments = (
    forward_checking()
)

# ---------------------------------------------------------
# CO5 - Probability
# ---------------------------------------------------------

probability_results = (
    bayesian_reasoning()
)

# ---------------------------------------------------------
# CO4 - Decision Making
# ---------------------------------------------------------

final_disease = (
    select_best_decision(
        probability_results,
        filtered_treatments
    )
)

# ---------------------------------------------------------
# FINAL OUTPUT
# ---------------------------------------------------------

print("\nFINAL DIAGNOSIS:\n")

print(
    f"Predicted Disease: "
    f"{final_disease}"
)

# ---------------------------------------------------------
# CO6 - Explainability
# ---------------------------------------------------------

explain_result(
    final_disease,
    filtered_treatments
)

# ---------------------------------------------------------
# Performance Summary
# ---------------------------------------------------------

print("\nPERFORMANCE SUMMARY:\n")

print(
    f"Symptoms Analyzed: "
    f"{len(patient['symptoms'])}"
)

print(
    f"Diseases Checked: "
    f"{len(diseases)}"
)

# ---------------------------------------------------------
# Failure Analysis
# ---------------------------------------------------------

failure_analysis()

# ---------------------------------------------------------
# Ethics & Limitations
# ---------------------------------------------------------

ethics_and_limitations()

print("\n========================================")
print("HYBRID AI PROCESS COMPLETED")
print("========================================")