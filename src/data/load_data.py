import pandas as pd

def load_raw_data(path: str, sep: str = ",", encoding: str | None = None) -> pd.DataFrame:
    return pd.read_csv(path, sep=sep, encoding=encoding)