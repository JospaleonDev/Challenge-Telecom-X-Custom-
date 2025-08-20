from pathlib import Path
import pandas as pd

ROOT=Path(__file__).resolve().parents[1]
DATA_RAW=ROOT/'data'/'raw'

def load_json_or_csv(name):
    path=DATA_RAW/name
    if not path.exists():
        raise FileNotFoundError('Place file in data/raw')
    if path.suffix=='.json':
        return pd.read_json(path, orient='records')
    return pd.read_csv(path)
