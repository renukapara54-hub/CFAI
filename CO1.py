# ------------------------------------------
# CO1 - Intelligent Agent Model
# Medical Diagnosis Reasoning Engine
# ------------------------------------------

from dataclasses import dataclass
from typing import List, Dict

# ------------------------------------------
# Patient State Representation
# ------------------------------------------

@dataclass
class PatientState:

    symptoms: List[str]
    age: int
    allergies: List[str]


# ------------------------------------------
# Diagnosis Agent
# ------------------------------------------

class DiagnosisAgent:

    def __init__(self):

        # Knowledge Base
        # Disease -> Symptoms

        self.knowledge_base: Dict[str, List[str]] = {

            "Flu": [
                "fever",
                "cough",
                "body_pain"
            ],

            "COVID": [
                "fever",
                "cough",
                "loss_of_smell"
            ],

            "Asthma": [
                "shortness_of_breath",
                "chest_tightness"
            ],

            "Migraine": [
                "headache",
                "nausea"
            ]
        }

    # --------------------------------------
    # Diagnosis Function
    # --------------------------------------

    def diagnose(self, patient: PatientState):

        possible_diseases = []

        print("\nChecking Diseases...\n")

        for disease, symptoms in self.knowledge_base.items():

            match_count = 0

            print(f"Checking {disease}")

            for symptom in symptoms:

                if symptom in patient.symptoms:

                    match_count += 1
                    print(f"Matched Symptom: {symptom}")

            print(f"Total Matches: {match_count}\n")

            # If at least 2 symptoms match
            if match_count >= 2:
                possible_diseases.append(disease)

        return possible_diseases


# ------------------------------------------
# Main Program
# ------------------------------------------

patient = PatientState(

    symptoms=[
        "fever",
        "cough",
        "loss_of_smell"
    ],

    age=22,

    allergies=[
        "penicillin"
    ]
)

agent = DiagnosisAgent()

result = agent.diagnose(patient)

print("--------------------------------")
print("Possible Diseases:")
print(result)
print("--------------------------------")