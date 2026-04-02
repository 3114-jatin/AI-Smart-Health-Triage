
from model import train_model

model = train_model()

def predict_risk(age, bmi, bp, cholesterol):
    features = [[age, bmi, bp, cholesterol]]
    prediction = model.predict(features)[0]

    if prediction == 0:
        return "Low Health Risk"
    elif prediction == 1:
        return "Moderate Health Risk"
    else:
        return "High Health Risk"
