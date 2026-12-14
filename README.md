# Lab 3 – Characterization of a DFB laser

Analysis code for Lab 3 of the course *Quantum Optics and Lasers* (Università degli Studi di Padova).
Device: Gooch & Housego DFB laser AA1406-194200-100-PM900-FCA-NA.

## Requirements

Python 3 with `numpy` and `matplotlib` only:

```bash
pip install -r Lab3_DFB_laser/requirements.txt
```

## How to run

```bash
cd Lab3_DFB_laser/analysis
python run_all.py
```

`run_all.py` runs the six tasks in this order: 1, 4, 2, 3, 5, 6. Task 4 runs before Task 2 because Task 2 needs the centre frequency at 25 °C. Each script can also be run alone (for example `python task3_IV_curve.py`) once the scripts it depends on have been run.

The figures are saved in `Lab3_DFB_laser/analysis/figures/`. The numerical results are saved in `Lab3_DFB_laser/analysis/results.json`.

## Files

| File | What it does |
|---|---|
| `common.py` | Paths, physical constants, data loaders, saving of results |
| `task1_PI_curve.py` | P–I curve (linear and log scale), straight-line fit from 46 to 80 mA → threshold current *I*<sub>th</sub> and slope efficiency η<sub>s</sub> |
| `task2_efficiencies.py` | Wall-plug efficiency *P*/(*IV*) versus current, differential quantum efficiency η<sub>d</sub> = η<sub>s</sub>·*e*/(*h*ν) |
| `task3_IV_curve.py` | I–V curve, straight-line fit for *I* ≥ 50 mA → series resistance *R*<sub>s</sub> |
| `task4_spectra.py` | For each of the 11 spectra (24–34 °C): centre frequency from a Gaussian fit of the peak, and SMSR (main mode minus strongest side mode outside ±10 GHz, in dB) |
| `task5_freq_vs_T.py` | Centre frequency versus temperature, straight-line fit → dν/dT and dλ/dT |
| `task6_datasheet_comparison.py` | Comparison of the results with the datasheet values |
| `run_all.py` | Runs all tasks in the right order |

## Data

```
Lab3_DFB_laser/Data/Data/laser current-voltage-power.txt     current (mA), voltage (V), power (µW) at 25 °C
Lab3_DFB_laser/Data/Data/laser spectra/Trace_24C_(...).wad   optical spectra, 24 °C to 34 °C
                                        ...                  columns: frequency (THz), wavelength (nm), power (mW)
```

## Main results

| Quantity | Value |
|---|---|
| Threshold current *I*<sub>th</sub> | 44.9 mA |
| Slope efficiency η<sub>s</sub> | 0.322 W/A |
| Maximum wall-plug efficiency | 15.1 % at 149 mA |
| Differential quantum efficiency η<sub>d</sub> | 0.40 |
| Series resistance *R*<sub>s</sub> | 3.90 Ω |
| Centre frequency at 25 °C | 194.3886 THz (1542.23 nm) |
| SMSR | 38.9–40.1 dB (mean 39.5 dB) |
| dν/dT | −12.14 GHz/°C |
| dλ/dT | +0.096 nm/°C |
