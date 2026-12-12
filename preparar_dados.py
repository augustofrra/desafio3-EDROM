"""Extrai o CSV dos cenários a partir do arquivo compactado do repositório."""
import gzip
import shutil
from pathlib import Path

base = Path(__file__).parent
origem = base / "dados" / "cenarios_maquina.csv.gz"
destino = base / "dados" / "cenarios_maquina.csv"

with gzip.open(origem, "rb") as arquivo_origem:
    with destino.open("wb") as arquivo_destino:
        shutil.copyfileobj(arquivo_origem, arquivo_destino)

print(f"Dados preparados em: {destino}")
