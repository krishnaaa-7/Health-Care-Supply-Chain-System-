from src.etl import transform_supply_chain
import pandas as pd

def test_transformation():
    df = pd.DataFrame({
        "quantity": [10, 20],
        "price": [2, 3]
    })
    df = transform_supply_chain(df)
    assert "total_cost" in df.columns
