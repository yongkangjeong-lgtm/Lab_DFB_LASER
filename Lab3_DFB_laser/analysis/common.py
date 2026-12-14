"""
common.py — shared helpers for the Lab 3 (DFB laser) analysis.

Folder layout assumed (scripts live in  <lab folder>/analysis/ ):
    <lab folder>/Data/Data/laser current-voltage-power.txt
    <lab folder>/Data/Data/laser spectra/Trace_XXC_(...).wad
Figures are written to  <lab folder>/analysis/figures/
Numerical results are collected in  <lab folder>/analysis/results.json
Only numpy + matplotlib are required.
"""
import json
import re
from pathlib import Path

import numpy as np

# ---------------------------------------------------------------- paths
HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "Data" / "Data"
FIG = HERE / "figures"
FIG.mkdir(exist_ok=True)
RESULTS = HERE / "results.json"

# ------------------------------------------------------------ constants
E_CHARGE = 1.602176634e-19   # C
H_PLANCK = 6.62607015e-34    # J s
C_LIGHT = 299792458.0        # m/s


# -------------------------------------------------------- data loaders
def load_pvi():
    """Return I [mA], V [V], P [mW] from the current-voltage-power file."""
    rows = []
    with open(DATA / "laser current-voltage-power.txt", encoding="utf-8", errors="ignore") as fh:
        for line in fh:
            parts = line.split()
            if len(parts) >= 3:
                try:
                    rows.append([float(parts[0]), float(parts[1]), float(parts[2])])
                except ValueError:
                    continue          # header line
    I_mA, V, P_uW = np.array(rows).T
    return I_mA, V, P_uW * 1e-3       # power converted to mW


def load_spectrum(path):
    """Return nu [THz], lam [nm], P [mW] from one WaveAnalyzer .wad file."""
    txt = Path(path).read_text(encoding="utf-8", errors="ignore")
    body = txt.split("Data:")[1].strip().split("\n")[1:]   # skip column header
    arr = np.array([[float(x) for x in l.split("\t")[:3]] for l in body if l.strip()])
    return arr[:, 0], arr[:, 1], arr[:, 2]


def spectrum_files():
    """List of (temperature [°C], path) sorted by temperature."""
    out = []
    for p in (DATA / "laser spectra").glob("*.wad"):
        m = re.search(r"Trace_(\d+)C", p.name)
        if m:
            out.append((float(m.group(1)), p))
    return sorted(out)


# ------------------------------------------------------------- results
def save_result(key, value):
    """Merge {key: value} into results.json."""
    data = json.loads(RESULTS.read_text()) if RESULTS.exists() else {}
    data[key] = value
    RESULTS.write_text(json.dumps(data, indent=2))


def load_results():
    return json.loads(RESULTS.read_text()) if RESULTS.exists() else {}
