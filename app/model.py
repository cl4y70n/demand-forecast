import pandas as pd
from sklearn.ensemble import RandomForestRegressor
import joblib

MODEL_PATH = "app/demand_model.pkl"

def train_model(df):
    X = df[['month','weekday','stock_level']]
    y = df['quantity_sold']
    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X, y)
    joblib.dump(model, MODEL_PATH)
    return model

def predict(model, df):
    X = df[['month','weekday','stock_level']]
    df['predicted_demand'] = model.predict(X)
    return df