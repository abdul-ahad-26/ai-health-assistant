import json
from agents import function_tool

@function_tool
def diagnose_symptoms(symptoms: str) -> dict:
    """
    Match user symptoms to diseases in dummy data.
    """
    with open("data/medical_data.json", "r") as f:
        data = json.load(f)["diseases"]

    symptoms_list = [s.strip().lower() for s in symptoms.split(",")]
    matches = []

    for disease in data:
        overlap = [s for s in disease["symptoms"] if s in symptoms_list]
        if overlap:
            matches.append({
                "name": disease["name"],
                "matched_symptoms": overlap,
                "advice": disease["advice"],
                "severity": disease["severity"]
            })

    if not matches:
        return {"message": "No matching condition found. Please consult a doctor."}

    return {"matches": matches}