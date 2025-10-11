"""Autograding script."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FILES = ROOT / "files"
DATA = FILES / "data"
PLOTS = FILES / "plots"

def test_homework():
    # CSV
    assert (DATA / "demanda-comercial-dias.csv").exists(), "files/data/demanda-comercial-dias.csv file is missing"

    # PNGs
    assert (PLOTS / "demanda-comercial-patrones-ejemplo.png").exists(), "files/plots/demanda-comercial-patrones-ejemplo.png file is missing"
    assert (PLOTS / "demanda-comercial-perfiles.png").exists(), "files/plots/demanda-comercial-perfiles.png file is missing"
    assert (PLOTS / "demanda-comercial.png").exists(), "files/plots/demanda-comercial.png file is missing"