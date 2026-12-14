"""Run Tasks 1–6 in order (Task 4 before Task 2 so that nu(25 °C) is available)."""
import runpy
from pathlib import Path

HERE = Path(__file__).resolve().parent
for name in ["task1_PI_curve", "task4_spectra", "task2_efficiencies",
             "task3_IV_curve", "task5_freq_vs_T", "task6_datasheet_comparison"]:
    print("\n" + "=" * 30, name, "=" * 30)
    runpy.run_path(str(HERE / f"{name}.py"), run_name="__main__")
