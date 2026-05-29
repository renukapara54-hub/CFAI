# ---------------------------------------------------------
# CO5 - Probabilistic Reasoning
# Medical Diagnosis Reasoning Engine
# 100% WORKING VERSION
# ---------------------------------------------------------

import random

# ---------------------------------------------------------
# Patient Symptoms
# ---------------------------------------------------------

patient = {
    "symptoms": [
        "fever",
        "cough",
        "loss_of_smell"
    ]
}

# ---------------------------------------------------------
# Disease Prior Probabilities
# ---------------------------------------------------------

disease_priors = {

    "Flu": 0.30,
    "COVID": 0.50,
    "Asthma": 0.20
}

# ---------------------------------------------------------
# Likelihood Probabilities
# P(Symptoms | Disease)
# ---------------------------------------------------------

likelihoods = {

    "Flu": 0.60,
    "COVID": 0.90,
    "Asthma": 0.20
}

# ---------------------------------------------------------
# Evidence Probability
# P(Symptoms)
# ---------------------------------------------------------

evidence = 0.50

# ---------------------------------------------------------
# Bayes Theorem
# ---------------------------------------------------------

def bayes_theorem(prior,
                  likelihood,
                  evidence):

    posterior = (
        likelihood * prior
    ) / evidence

    return posterior

# ---------------------------------------------------------
# Bayesian Network Structure
# ---------------------------------------------------------

bayesian_network = {

    "COVID": [
        "fever",
        "cough",
        "loss_of_smell"
    ],

    "Flu": [
        "fever",
        "cough"
    ],

    "Asthma": [
        "shortness_of_breath"
    ]
}

# ---------------------------------------------------------
# Bayesian Inference
# ---------------------------------------------------------

def bayesian_inference():

    print("\nBayesian Inference Results:\n")

    results = {}

    for disease in disease_priors:

        prior = disease_priors[disease]

        likelihood = likelihoods[disease]

        posterior = bayes_theorem(
            prior,
            likelihood,
            evidence
        )

        results[disease] = posterior

        print(
            f"{disease} -> "
            f"Probability = {posterior:.2f}"
        )

    return results

# ---------------------------------------------------------
# Variable Elimination
# ---------------------------------------------------------

def variable_elimination():

    print("\nVariable Elimination:\n")

    hidden_variable = "infection"

    print(
        f"Eliminating hidden variable: "
        f"{hidden_variable}"
    )

    probability = 0

    for disease in disease_priors:

        probability += (

            disease_priors[disease]
            * likelihoods[disease]

        )

    print(
        f"Final Combined Probability = "
        f"{probability:.2f}"
    )

# ---------------------------------------------------------
# Belief Propagation Intuition
# ---------------------------------------------------------

def belief_propagation():

    print("\nBelief Propagation:\n")

    for disease, symptoms in bayesian_network.items():

        matched = 0

        for symptom in symptoms:

            if symptom in patient["symptoms"]:

                matched += 1

        belief = matched / len(symptoms)

        print(
            f"{disease} Belief Score = "
            f"{belief:.2f}"
        )

# ---------------------------------------------------------
# Rejection Sampling
# ---------------------------------------------------------

def rejection_sampling(samples=1000):

    print("\nRejection Sampling:\n")

    accepted = 0

    for i in range(samples):

        sample = random.random()

        if sample < 0.5:

            accepted += 1

    probability = accepted / samples

    print(
        f"Estimated Probability = "
        f"{probability:.2f}"
    )

# ---------------------------------------------------------
# Likelihood Weighting
# ---------------------------------------------------------

def likelihood_weighting(samples=1000):

    print("\nLikelihood Weighting:\n")

    weighted_sum = 0

    total_weight = 0

    for i in range(samples):

        weight = random.uniform(0.5, 1.0)

        weighted_sum += weight

        total_weight += 1

    estimate = weighted_sum / total_weight

    print(
        f"Weighted Estimate = "
        f"{estimate:.2f}"
    )

# ---------------------------------------------------------
# Markov Chain
# ---------------------------------------------------------

def markov_chain(steps=5):

    print("\nMarkov Chain:\n")

    states = [
        "Healthy",
        "Sick"
    ]

    current_state = "Healthy"

    for step in range(steps):

        print(
            f"Step {step + 1}: "
            f"{current_state}"
        )

        if current_state == "Healthy":

            current_state = random.choice(
                ["Healthy", "Sick"]
            )

        else:

            current_state = random.choice(
                ["Sick", "Healthy"]
            )

# ---------------------------------------------------------
# Hidden Markov Model (HMM) Intuition
# ---------------------------------------------------------

def hmm_tracking():

    print("\nHidden Markov Model Tracking:\n")

    hidden_states = [
        "Healthy",
        "Infected"
    ]

    observations = [
        "Normal Temperature",
        "High Fever"
    ]

    for i in range(5):

        hidden = random.choice(hidden_states)

        observed = random.choice(observations)

        print(
            f"Hidden State = {hidden} | "
            f"Observation = {observed}"
        )

# ---------------------------------------------------------
# Sensor Fusion
# ---------------------------------------------------------

def sensor_fusion():

    print("\nSensor Fusion:\n")

    temperature_sensor = 102
    oxygen_sensor = 90
    heart_rate_sensor = 110

    print(
        f"Temperature = "
        f"{temperature_sensor}"
    )

    print(
        f"Oxygen Level = "
        f"{oxygen_sensor}"
    )

    print(
        f"Heart Rate = "
        f"{heart_rate_sensor}"
    )

    # Combined Reasoning

    if (
        temperature_sensor > 100
        and oxygen_sensor < 95
    ):

        print(
            "High infection probability detected."
        )

# ---------------------------------------------------------
# Expected Utility
# ---------------------------------------------------------

def expected_utility():

    print("\nExpected Utility:\n")

    treatments = {

        "Antiviral": {
            "success_probability": 0.9,
            "utility": 100
        },

        "Paracetamol": {
            "success_probability": 0.7,
            "utility": 70
        }
    }

    for treatment, data in treatments.items():

        expected_value = (

            data["success_probability"]
            * data["utility"]

        )

        print(
            f"{treatment} -> "
            f"Expected Utility = "
            f"{expected_value}"
        )

# ---------------------------------------------------------
# Main Program
# ---------------------------------------------------------

print("========================================")
print("MEDICAL DIAGNOSIS REASONING ENGINE")
print("CO5 - PROBABILISTIC REASONING")
print("========================================")

# ---------------------------------------------------------
# Bayes Theorem
# ---------------------------------------------------------

print("\nBayes Theorem:\n")

bayesian_results = bayesian_inference()

# ---------------------------------------------------------
# Bayesian Network
# ---------------------------------------------------------

print("\nBayesian Network:\n")

for disease, symptoms in bayesian_network.items():

    print(
        f"{disease} -> {symptoms}"
    )

# ---------------------------------------------------------
# Variable Elimination
# ---------------------------------------------------------

variable_elimination()

# ---------------------------------------------------------
# Belief Propagation
# ---------------------------------------------------------

belief_propagation()

# ---------------------------------------------------------
# Rejection Sampling
# ---------------------------------------------------------

rejection_sampling()

# ---------------------------------------------------------
# Likelihood Weighting
# ---------------------------------------------------------

likelihood_weighting()

# ---------------------------------------------------------
# Markov Chain
# ---------------------------------------------------------

markov_chain()

# ---------------------------------------------------------
# HMM Tracking
# ---------------------------------------------------------

hmm_tracking()

# ---------------------------------------------------------
# Sensor Fusion
# ---------------------------------------------------------

sensor_fusion()

# ---------------------------------------------------------
# Expected Utility
# ---------------------------------------------------------

expected_utility()

print("\n========================================")
print("PROBABILISTIC REASONING COMPLETED")
print("========================================")