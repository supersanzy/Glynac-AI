import pandas as pd
from huggingface_hub import hf_hub_download

def read_csv(file_path):
    try:
        df = pd.read_csv(file_path, header=0, delimiter=",")
        return df
    except FileNotFoundError as e:
        raise ValueError(f"File doesn't exist, {file_path}")

