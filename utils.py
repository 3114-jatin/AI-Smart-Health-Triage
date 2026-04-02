
def symptom_analysis(symptoms):

    symptoms = [s.strip().lower() for s in symptoms.split(",")]

    if "chest pain" in symptoms:
        return "Possible cardiac condition. Seek medical attention immediately."

    if "fever" in symptoms and "cough" in symptoms:
        return "Possible respiratory infection."

    if "headache" in symptoms:
        return "Could be stress, dehydration, or migraine."

    if "fatigue" in symptoms:
        return "May indicate infection, anemia, or stress."

    return "Symptoms require further medical analysis."
