
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

def train_model():
    data = pd.read_csv("data/sample_health_data.csv")

    X = data[[
        "age",
        "bmi",
        "bp",
        "cholesterol"
    ]]

    y = data["risk"]

    model = RandomForestClassifier()
    model.fit(X, y)

    return model
