import pandas as pd

def load_data(path):
    df = pd.read_csv(path, parse_dates=['date'])
    return df

def preprocess(df):
    df['quantity_sold'] = df['quantity_sold'].fillna(0)
    df['stock_level'] = df['stock_level'].fillna(0)
    df['day'] = df['date'].dt.day
    df['month'] = df['date'].dt.month
    df['weekday'] = df['date'].dt.weekday
    df = df.sort_values(by=['product_id','date'])
    return df