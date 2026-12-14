"""
Task 2 — Efficiencies.
Wall-plug efficiency  eta_wp = P / (I V)  as a function of I,
differential quantum efficiency  eta_d = eta_s * e / (h nu).
Run after task1 and task4 (uses eta_s and the 25 °C centre frequency).
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from common import load_pvi, load_results, save_result, FIG, E_CHARGE, H_PLANCK

I, V, P = load_pvi()                       # mA, V, mW
r = load_results()

# ---- wall-plug efficiency ------------------------------------------------
eta_wp = (P * 1e-3) / (I * 1e-3 * V)        # W / W
k = int(np.argmax(eta_wp))
print(f"maximum wall-plug efficiency = {eta_wp[k]*100:.1f} % at I = {I[k]:.0f} mA")

# ---- differential quantum efficiency -------------------------------------
eta_s = r["task1"]["eta_s_W_per_A"]
nu_THz = r["task4"]["center_THz_at_25C"]   # 25 °C emission frequency
h_nu_eV = H_PLANCK * nu_THz * 1e12 / E_CHARGE
eta_d = eta_s / h_nu_eV                    # (W/A) / V
print(f"h*nu = {h_nu_eV:.3f} eV  (nu = {nu_THz:.3f} THz)")
print(f"differential quantum efficiency eta_d = {eta_d:.2f}")

save_result("task2", {"eta_wp_max": float(eta_wp[k]), "I_at_eta_wp_max_mA": float(I[k]),
                      "nu_used_THz": nu_THz, "h_nu_eV": h_nu_eV, "eta_d": eta_d})

# ---- figure ---------------------------------------------------------------
fig, ax = plt.subplots(figsize=(6, 4.2))
ax.plot(I, eta_wp * 100, "o-", ms=4)
ax.set_xlabel("Current I (mA)")
ax.set_ylabel("Wall-plug efficiency $\\eta_{wp}$ (%)")
ax.set_title("Wall-plug efficiency $P/(IV)$ at 25 °C")
ax.grid(alpha=0.3)
fig.tight_layout()
fig.savefig(FIG / "task2_wallplug.png", dpi=200)
print("saved", FIG / "task2_wallplug.png")
