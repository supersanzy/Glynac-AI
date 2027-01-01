import pandas as pd


def read_csv(file_path):
    try:
        df = pd.read_csv(file_path, header=0, delimiter=",")
        if df.empty:
            print(f"DataFrame is empty")
        if df is not None and not df.empty:
            print("DataFrame safe to process")
            return df
    except FileNotFoundError as e:
        raise ValueError(f"File doesn't exist, {file_path}") from e
    
