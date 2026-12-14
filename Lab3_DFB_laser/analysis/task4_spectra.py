"""
Task 4 — Spectra.
For each of the 11 traces (24–34 °C):
  * centre frequency of the laser peak: Gaussian curve fit around the maximum
    (done as a parabola fit of ln P, which is the same thing);
  * side-mode suppression ratio SMSR = P_main - P_strongest side mode (in dB).
Figures:
  task4_spectra_all.png  frequency–power (mW) of all 11 traces
  task4_peak_fits.png    peak of each trace with the Gaussian fit and nu_c
  task4_smsr.png         each trace in dBm with main mode, side mode and SMSR
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from common import spectrum_files, load_spectrum, save_result, FIG

FIT_FRAC = 0.25      # samples with P > FIT_FRAC * P_max are used for the peak fit
EXCL_GHZ = 10.0      # the main peak occupies |offset| < 10 GHz; side modes are searched outside

rows = []
spectra = {}
print(f"{'T (°C)':>6} {'nu_c (THz)':>12} {'side mode offset (GHz)':>23} {'SMSR (dB)':>10}")
for T, path in spectrum_files():
    nu, lam, P = load_spectrum(path)                 # THz, nm, mW
    dBm = 10 * np.log10(P)
    i0 = int(np.argmax(P))

    # centre frequency: vertex of a parabola fitted to ln(P) near the maximum
    win = np.where(P > FIT_FRAC * P[i0])[0]
    win = win[np.abs(nu[win] - nu[i0]) < 0.002]      # keep the peak itself (±2 GHz)
    x = (nu[win] - nu[i0]) * 1e3                     # GHz, relative to max sample
    c2, c1, c0 = np.polyfit(x, np.log(P[win]), 2)
    nu_c = nu[i0] + (-c1 / (2 * c2)) * 1e-3          # THz

    # SMSR: strongest point outside the ±10 GHz window around the main peak
    outside = np.abs(nu - nu[i0]) * 1e3 > EXCL_GHZ
    j = int(np.argmax(np.where(outside, P, -np.inf)))
    smsr = dBm[i0] - dBm[j]

    spectra[T] = dict(nu=nu, P=P, dBm=dBm, i0=i0, j=j, nu_c=nu_c, fit=(c2, c1, c0))
    rows.append(dict(T=T, nu_c=nu_c, side_offset_GHz=(nu[j] - nu[i0]) * 1e3, SMSR_dB=smsr))
    print(f"{T:6.0f} {nu_c:12.5f} {(nu[j]-nu[i0])*1e3:+23.1f} {smsr:10.1f}")

smsr_all = [r["SMSR_dB"] for r in rows]
print(f"SMSR: {min(smsr_all):.1f}–{max(smsr_all):.1f} dB, mean {np.mean(smsr_all):.1f} dB")

save_result("task4", {
    "rows": rows,
    "center_THz_at_25C": [r["nu_c"] for r in rows if r["T"] == 25][0],
    "SMSR_mean_dB": float(np.mean(smsr_all)),
    "SMSR_min_dB": float(min(smsr_all)),
    "SMSR_max_dB": float(max(smsr_all)),
})

Ts = sorted(spectra)
cmap = plt.cm.coolwarm

# ---- Figure 1: frequency–power (mW, linear) of all traces ----
fig, ax = plt.subplots(figsize=(8, 4))
for T in Ts:
    d = spectra[T]
    m = np.abs(d["nu"] - 194.34) < 0.09
    ax.plot(d["nu"][m], d["P"][m], lw=1, color=cmap((T - 24) / 10), label=f"{T:.0f} °C")
ax.set_xlabel("Frequency (THz)")
ax.set_ylabel("Power (mW)")
ax.set_title("Spectra at 24–34 °C (linear scale)")
ax.legend(fontsize=7, ncol=2)
ax.grid(alpha=0.3)
fig.tight_layout()
fig.savefig(FIG / "task4_spectra_all.png", dpi=200)

# ---- Figure 2: Gaussian fit of the peak for every temperature ----
fig, axs = plt.subplots(3, 4, figsize=(13, 8.5))
for k, ax in enumerate(axs.flat):
    if k >= len(Ts):
        ax.axis("off")
        continue
    T = Ts[k]
    d = spectra[T]
    nu, P, i0, nu_c = d["nu"], d["P"], d["i0"], d["nu_c"]
    x = (nu - nu[i0]) * 1e3                                  # GHz from max sample
    m = np.abs(x) < 1.2
    ax.plot(x[m], P[m], "o", ms=3, color="k", label="data")
    xx = np.linspace(-0.8, 0.8, 200)
    ax.plot(xx, np.exp(np.polyval(d["fit"], xx)), color="tab:red", lw=1.2, label="Gaussian fit")
    xc = (nu_c - nu[i0]) * 1e3
    ax.axvline(xc, color="tab:red", ls="--", lw=0.8)
    ax.set_title(f"{T:.0f} °C:  $\\nu_c$ = {nu_c:.4f} THz", fontsize=9)
    ax.set_xlabel("offset from highest point (GHz)", fontsize=8)
    ax.set_ylabel("Power (mW)", fontsize=8)
    ax.tick_params(labelsize=7)
    ax.grid(alpha=0.3)
    if k == 0:
        ax.legend(fontsize=7)
fig.tight_layout()
fig.savefig(FIG / "task4_peak_fits.png", dpi=200)

# ---- Figure 3: SMSR for every temperature (dBm) ----
fig, axs = plt.subplots(3, 4, figsize=(13, 8.5))
for k, ax in enumerate(axs.flat):
    if k >= len(Ts):
        ax.axis("off")
        continue
    T = Ts[k]
    d = spectra[T]
    nu, dBm, i0, j = d["nu"], d["dBm"], d["i0"], d["j"]
    x = (nu - nu[i0]) * 1e3
    m = np.abs(x) < 130
    ax.plot(x[m], dBm[m], lw=0.6, color="k")
    ax.axvspan(-EXCL_GHZ, EXCL_GHZ, color="tab:blue", alpha=0.15)
    ax.plot(x[i0], dBm[i0], "o", ms=4, color="tab:blue")
    ax.plot(x[j], dBm[j], "o", ms=4, color="tab:red")
    ax.annotate("", xy=(x[j], dBm[j]), xytext=(x[j], dBm[i0]),
                arrowprops=dict(arrowstyle="<->", color="tab:red", lw=1))
    ax.axhline(dBm[i0], color="tab:blue", lw=0.6, ls=":")
    ax.text(x[j] + 4, (dBm[i0] + dBm[j]) / 2, f"{dBm[i0]-dBm[j]:.1f} dB", color="tab:red", fontsize=8)
    ax.set_title(f"{T:.0f} °C:  SMSR = {dBm[i0]:.1f} − ({dBm[j]:.1f}) = {dBm[i0]-dBm[j]:.1f} dB", fontsize=8.5)
    ax.set_xlabel("offset from main mode (GHz)", fontsize=8)
    ax.set_ylabel("Power (dBm)", fontsize=8)
    ax.set_ylim(-65, 5)
    ax.tick_params(labelsize=7)
    ax.grid(alpha=0.3)
fig.tight_layout()
fig.savefig(FIG / "task4_smsr.png", dpi=200)
print("saved figures")
