import pandas as pd
import os
from database import get_engine

# Absolute base directory (works locally + in Docker)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")

def extract_csv(filename):
    path = os.path.join(DATA_DIR, filename)
    return pd.read_csv(path)

def transform_supply_chain(df):
    df.columns = df.columns.str.lower()
    df["total_cost"] = df["quantity"] * df["price"]
    df.dropna(inplace=True)
    return df

def load_to_db(df, table_name):
    engine = get_engine()
    df.to_sql(table_name, engine, if_exists="replace", index=False)

def run_etl(filename, table_name):
    df = extract_csv(filename)
    df = transform_supply_chain(df)
    load_to_db(df, table_name)
