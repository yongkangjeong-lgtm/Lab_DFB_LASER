"""
Task 3 — I–V curve.
Plot V versus I and estimate the series resistance R_s = dV/dI above threshold.
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from common import load_pvi, save_result, FIG

I, V, P = load_pvi()                       # mA, V, mW

FIT_MIN = 50.0                             # mA, above threshold
sel = I >= FIT_MIN
R_s, V0 = np.polyfit(I[sel] * 1e-3, V[sel], 1)   # V = R_s * I + V0  (I in A)
print(f"linear fit I >= {FIT_MIN:.0f} mA: V = {R_s:.2f} ohm * I + {V0:.3f} V")
print(f"series resistance R_s = {R_s:.2f} ohm")

save_result("task3", {"fit_min_mA": FIT_MIN, "R_s_ohm": R_s, "V0_V": V0})

fig, ax = plt.subplots(figsize=(6, 4.2))
ax.plot(I, V, "o", ms=4, label="data")
xx = np.linspace(FIT_MIN, I.max(), 50)
ax.plot(xx, R_s * xx * 1e-3 + V0, "r-", lw=1.2,
        label=f"linear fit (I ≥ {FIT_MIN:.0f} mA): $R_s$ = {R_s:.2f} Ω")
ax.set_xlabel("Current I (mA)")
ax.set_ylabel("Voltage V (V)")
ax.set_title("I–V curve at 25 °C")
ax.legend(fontsize=8)
ax.grid(alpha=0.3)
fig.tight_layout()
fig.savefig(FIG / "task3_IV_curve.png", dpi=200)
print("saved", FIG / "task3_IV_curve.png")
