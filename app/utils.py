import pandas as pd

def save_predictions(df, path='reports/predictions.csv'):
    df.to_csv(path, index=False)