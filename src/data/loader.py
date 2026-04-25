import pandas as pd

def load_data(path: str) -> pd.DataFrame:
    df = pd.read_json(path, lines=True)
    return df