"""Descarga el dataset UCI 336 y conserva una copia local."""
from pathlib import Path
import pandas as pd
from ucimlrepo import fetch_ucirepo

ROOT = Path(__file__).resolve().parents[1]

def cargar_datos():
    """Devuelve los datos originales sin imputación."""
    dataset = fetch_ucirepo(id=336)
    return pd.concat([dataset.data.features, dataset.data.targets], axis=1)

if __name__ == "__main__":
    df = cargar_datos()
    destino = ROOT / "data/raw/ckd.csv"
    destino.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(destino, index=False)
    print(f"Guardado: {destino} | dimensiones: {df.shape}")
