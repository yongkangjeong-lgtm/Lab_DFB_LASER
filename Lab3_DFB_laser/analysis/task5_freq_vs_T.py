"""
Task 5 — Centre frequency versus temperature.
Linear fit nu(T) -> dnu/dT ; conversion to dlambda/dT = -(lambda^2/c) dnu/dT.
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from common import load_results, save_result, FIG, C_LIGHT

rows = load_results()["task4"]["rows"]
T = np.array([r["T"] for r in rows])
nu = np.array([r["nu_c"] for r in rows])          # THz

slope, icpt = np.polyfit(T, nu, 1)                # THz/°C, THz
dnu_dT = slope * 1e3                              # GHz/°C
max_res = np.abs(nu - (slope * T + icpt)).max() * 1e3   # GHz (linearity check)

lam25 = C_LIGHT / ((slope * 25 + icpt) * 1e12) * 1e9      # nm
dlam_dT = -(lam25 * 1e-9) ** 2 / C_LIGHT * (slope * 1e12) * 1e9   # nm/°C

print(f"dnu/dT     = {dnu_dT:.2f} GHz/°C   (max deviation from the line: {max_res:.2f} GHz)")
print(f"dlambda/dT = {dlam_dT:.4f} nm/°C   (lambda(25 °C) = {lam25:.2f} nm)")

save_result("task5", {"dnu_dT_GHz_per_C": dnu_dT, "dlam_dT_nm_per_C": dlam_dT,
                      "lam_25C_nm": lam25, "max_residual_GHz": max_res})

fig, ax = plt.subplots(figsize=(6, 4.2))
ax.plot(T, nu, "o", label="centre frequency (Task 4)")
xx = np.linspace(23.5, 34.5, 50)
ax.plot(xx, slope * xx + icpt, "r-", lw=1.2, label=f"linear fit: $d\\nu/dT$ = {dnu_dT:.2f} GHz/°C")
ax.set_xlabel("Chip temperature T (°C)")
ax.set_ylabel("Centre frequency $\\nu_c$ (THz)")
ax.set_title("Centre frequency vs temperature")
ax.legend(fontsize=8)
ax.grid(alpha=0.3)
fig.tight_layout()
fig.savefig(FIG / "task5_freq_vs_T.png", dpi=200)
print("saved", FIG / "task5_freq_vs_T.png")
