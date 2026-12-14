"""
Task 1 — P–I curve.
Plot P versus I (linear and logarithmic scale). Linear fit above threshold
-> threshold current I_th (x-intercept) and slope efficiency eta_s = dP/dI.
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from common import load_pvi, save_result, FIG

I, V, P = load_pvi()                      # mA, V, mW

# linear part just above threshold (the power jumps between 45.1 and 46.0 mA)
FIT_MIN, FIT_MAX = 46.0, 80.0             # mA
sel = (I >= FIT_MIN) & (I <= FIT_MAX)
a, b = np.polyfit(I[sel], P[sel], 1)      # P = a*I + b   (mW, mA)

eta_s = a                                 # mW/mA = W/A
I_th = -b / a                             # x-intercept

print(f"linear fit {FIT_MIN:.0f}-{FIT_MAX:.0f} mA: P = {a:.4f} * I + {b:.3f}   [mW, mA]")
print(f"threshold current  I_th  = {I_th:.1f} mA")
print(f"slope efficiency   eta_s = {eta_s:.3f} W/A")

save_result("task1", {"fit_range_mA": [FIT_MIN, FIT_MAX],
                      "I_th_mA": I_th, "eta_s_W_per_A": eta_s, "intercept_mW": b})

# ---- figure: linear + log -------------------------------------------------
fig, ax = plt.subplots(1, 2, figsize=(11, 4.2))
xx = np.linspace(I_th, I.max(), 200)

ax[0].plot(I, P, "o", ms=4, label="data")
ax[0].plot(xx, a * xx + b, "r-", lw=1.2,
           label=f"linear fit ({FIT_MIN:.0f}–{FIT_MAX:.0f} mA)")
ax[0].axvline(I_th, color="gray", ls="--", lw=0.8)
ax[0].set_xlabel("Current I (mA)")
ax[0].set_ylabel("Fiber-coupled power P (mW)")
ax[0].set_title("P–I curve (linear scale)")
ax[0].legend(fontsize=8)
ax[0].grid(alpha=0.3)

ax[1].semilogy(I[P > 0], P[P > 0], "o", ms=4, label="data")
ax[1].axvline(I_th, color="gray", ls="--", lw=0.8, label=f"$I_{{th}}$ = {I_th:.1f} mA")
ax[1].set_xlabel("Current I (mA)")
ax[1].set_ylabel("P (mW)")
ax[1].set_title("P–I curve (log scale)")
ax[1].legend(fontsize=8)
ax[1].grid(alpha=0.3, which="both")

fig.tight_layout()
fig.savefig(FIG / "task1_PI_curve.png", dpi=200)
print("saved", FIG / "task1_PI_curve.png")
