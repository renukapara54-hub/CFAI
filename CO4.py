# ---------------------------------------------------------
# CO4 - Decision Making & Game Reasoning
# Medical Diagnosis Reasoning Engine
# 100% WORKING VERSION
# ---------------------------------------------------------

import math
import random

# ---------------------------------------------------------
# Patient Information
# ---------------------------------------------------------

patient = {
    "symptoms": ["fever", "cough"],
    "severity": 7
}

# ---------------------------------------------------------
# Treatment Database
# success_rate = benefit
# side_effect_risk = risk
# cost = treatment cost
# ---------------------------------------------------------

treatments = {

    "Antiviral": {
        "success_rate": 90,
        "side_effect_risk": 10,
        "cost": 50
    },

    "Paracetamol": {
        "success_rate": 75,
        "side_effect_risk": 5,
        "cost": 20
    },

    "Oxygen Support": {
        "success_rate": 95,
        "side_effect_risk": 20,
        "cost": 100
    }
}

# ---------------------------------------------------------
# Utility Function
# Utility = Benefit - Risk - Cost Factor
# ---------------------------------------------------------

def utility_function(success_rate,
                     side_effect_risk,
                     cost):

    utility = (
        success_rate
        - side_effect_risk
        - (cost * 0.2)
    )

    return utility

# ---------------------------------------------------------
# Evaluation Function
# ---------------------------------------------------------

def evaluate_treatment(treatment_name):

    data = treatments[treatment_name]

    score = utility_function(
        data["success_rate"],
        data["side_effect_risk"],
        data["cost"]
    )

    return score

# ---------------------------------------------------------
# Minimax Algorithm
# ---------------------------------------------------------

def minimax(depth,
            maximizing_player,
            treatment_list):

    # Depth Limit Reached

    if depth == 0 or len(treatment_list) == 0:

        return 0

    # Maximizing Player
    # AI chooses best treatment

    if maximizing_player:

        best_value = -math.inf

        for treatment in treatment_list:

            value = evaluate_treatment(treatment)

            value += minimax(
                depth - 1,
                False,
                []
            )

            best_value = max(
                best_value,
                value
            )

        return best_value

    # Minimizing Player
    # Worst-case complication

    else:

        worst_value = math.inf

        for treatment in treatment_list:

            value = evaluate_treatment(treatment)

            value -= minimax(
                depth - 1,
                True,
                []
            )

            worst_value = min(
                worst_value,
                value
            )

        return worst_value

# ---------------------------------------------------------
# Alpha-Beta Pruning
# ---------------------------------------------------------

def alpha_beta(depth,
               alpha,
               beta,
               maximizing_player,
               treatment_list):

    # Depth Limit

    if depth == 0 or len(treatment_list) == 0:

        return 0

    # Maximizing Player

    if maximizing_player:

        value = -math.inf

        for treatment in treatment_list:

            score = evaluate_treatment(treatment)

            value = max(value, score)

            alpha = max(alpha, value)

            # Beta Cutoff

            if beta <= alpha:

                break

        return value

    # Minimizing Player

    else:

        value = math.inf

        for treatment in treatment_list:

            score = evaluate_treatment(treatment)

            value = min(value, score)

            beta = min(beta, value)

            # Alpha Cutoff

            if beta <= alpha:

                break

        return value

# ---------------------------------------------------------
# Policy Selection
# ---------------------------------------------------------

def select_best_policy():

    best_treatment = None

    best_score = -math.inf

    for treatment in treatments:

        score = evaluate_treatment(treatment)

        print(
            f"{treatment} "
            f"Utility Score = {score}"
        )

        if score > best_score:

            best_score = score
            best_treatment = treatment

    return best_treatment, best_score

# ---------------------------------------------------------
# Iterative Deepening Concept
# ---------------------------------------------------------

def iterative_deepening(max_depth):

    print("\nIterative Deepening Search:\n")

    for depth in range(1, max_depth + 1):

        score = minimax(
            depth,
            True,
            list(treatments.keys())
        )

        print(
            f"Depth {depth} "
            f"-> Score: {score}"
        )

# ---------------------------------------------------------
# Expectimax Concept
# Stochastic Decision Making
# ---------------------------------------------------------

def expectimax():

    expected_values = {}

    for treatment in treatments:

        data = treatments[treatment]

        success_probability = (
            data["success_rate"] / 100
        )

        failure_probability = (
            1 - success_probability
        )

        expected_utility = (

            success_probability * 100

            -

            failure_probability
            * data["side_effect_risk"]

        )

        expected_values[treatment] = (
            expected_utility
        )

    return expected_values

# ---------------------------------------------------------
# Bounded Rationality
# ---------------------------------------------------------

def bounded_rationality():

    # Quick decision under limited resources

    random_treatment = random.choice(
        list(treatments.keys())
    )

    return random_treatment

# ---------------------------------------------------------
# Multi-Agent Reasoning
# ---------------------------------------------------------

def multi_agent_reasoning():

    doctor_agent = "Antiviral"

    patient_agent = "Paracetamol"

    print("\nDoctor Suggestion:")
    print(doctor_agent)

    print("\nPatient Preference:")
    print(patient_agent)

    # Final Decision

    final_decision = doctor_agent

    return final_decision

# ---------------------------------------------------------
# Main Program
# ---------------------------------------------------------

print("========================================")
print("MEDICAL DIAGNOSIS REASONING ENGINE")
print("CO4 - DECISION MAKING MODULE")
print("========================================")

# ---------------------------------------------------------
# Utility Function
# ---------------------------------------------------------

print("\nTreatment Utility Scores:\n")

for treatment in treatments:

    score = evaluate_treatment(treatment)

    print(
        f"{treatment} -> "
        f"Utility Score = {score}"
    )

# ---------------------------------------------------------
# Best Policy Selection
# ---------------------------------------------------------

print("\nBest Treatment Policy:\n")

best_treatment, best_score = (
    select_best_policy()
)

print(
    f"\nSelected Treatment: "
    f"{best_treatment}"
)

print(
    f"Best Utility Score: "
    f"{best_score}"
)

# ---------------------------------------------------------
# Minimax
# ---------------------------------------------------------

print("\nMinimax Result:\n")

minimax_score = minimax(
    2,
    True,
    list(treatments.keys())
)

print(
    f"Minimax Score = "
    f"{minimax_score}"
)

# ---------------------------------------------------------
# Alpha-Beta Pruning
# ---------------------------------------------------------

print("\nAlpha-Beta Result:\n")

alpha_beta_score = alpha_beta(
    2,
    -math.inf,
    math.inf,
    True,
    list(treatments.keys())
)

print(
    f"Alpha-Beta Score = "
    f"{alpha_beta_score}"
)

# ---------------------------------------------------------
# Iterative Deepening
# ---------------------------------------------------------

iterative_deepening(3)

# ---------------------------------------------------------
# Expectimax
# ---------------------------------------------------------

print("\nExpectimax Expected Utilities:\n")

expectimax_result = expectimax()

for treatment, value in expectimax_result.items():

    print(
        f"{treatment} -> "
        f"Expected Utility = {value}"
    )

# ---------------------------------------------------------
# Bounded Rationality
# ---------------------------------------------------------

print("\nBounded Rationality Decision:\n")

quick_decision = bounded_rationality()

print(
    f"Quick Treatment Selected: "
    f"{quick_decision}"
)

# ---------------------------------------------------------
# Multi-Agent Reasoning
# ---------------------------------------------------------

print("\nMulti-Agent Reasoning:\n")

final_decision = multi_agent_reasoning()

print(
    f"\nFinal Decision: "
    f"{final_decision}"
)

print("\n========================================")
print("DECISION PROCESS COMPLETED")
print("========================================")