"""Run the Group 15 notebooks in separate kernels, in dependency order."""
import argparse
import os
from pathlib import Path
import sys

import nbformat
from nbclient import NotebookClient


def run(city):
    filename = f"Airbnb_Project_Guided_{city}.ipynb"
    notebook = nbformat.read(filename, as_version=4)
    nbformat.validate(notebook)
    print(f"Running {filename}", flush=True)
    client = NotebookClient(notebook, kernel_name="python3", timeout=7200, allow_errors=False)
    client.on_cell_start = lambda cell, cell_index: (
        print(city, cell_index, cell.source.splitlines()[0][:66], flush=True)
        if cell.cell_type == "code" and cell.source.strip() else None
    )
    client.execute()
    output = Path("outputs") / filename
    output.parent.mkdir(exist_ok=True)
    nbformat.write(notebook, output)
    print(f"Completed {output}", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full-text", action="store_true", help="Include optional guest language and sentiment measures.")
    parser.add_argument("--city", choices=["Edinburgh", "Istanbul"], help="Run one notebook; Istanbul requires Edinburgh outputs.")
    args = parser.parse_args()
    os.chdir(Path(__file__).resolve().parent)
    os.environ["PATH"] = str(Path(sys.executable).parent) + os.pathsep + os.environ["PATH"]
    os.environ["BU7154_FULL_TEXT"] = "1" if args.full_text else "0"
    os.environ["OPENBLAS_NUM_THREADS"] = "1"
    os.environ["OMP_NUM_THREADS"] = "1"
    os.environ["PYTHONUTF8"] = "1"
    for name in [args.city] if args.city else ["Edinburgh", "Istanbul"]:
        run(name)
