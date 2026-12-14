"""
Task 6 — Comparison with the datasheet (G&H DS-7009 Rev 11, AA1406-194200-100-PM900-FCA-NA).
Prints measured vs specified I_th, eta_s, dnu/dT, SMSR and frequency at 25 °C.
"""
import numpy as np
from common import load_results, save_result, spectrum_files, load_spectrum

r = load_results()
I_th = r["task1"]["I_th_mA"]
eta_s = r["task1"]["eta_s_W_per_A"]
dnu_dT = r["task5"]["dnu_dT_GHz_per_C"]
smsr = r["task4"]["SMSR_mean_dB"]
nu25 = r["task4"]["center_THz_at_25C"]

# eta_s is not in the datasheet; it guarantees P_op >= 100 mW at I_op (typ. 375 mA)
P_at_Iop = eta_s * (375.0 - I_th)                 # mW, straight-line extrapolation

rows = [
    ("Threshold current I_th", f"{I_th:.1f} mA", "50 mA (typ.)"),
    ("Slope efficiency eta_s", f"{eta_s:.3f} W/A  (-> {P_at_Iop:.0f} mW at 375 mA)", ">= 100 mW at I_op = 375 mA (typ.)"),
    ("Tuning dnu/dT", f"{dnu_dT:.2f} GHz/°C", "-12.5 GHz/°C (typ.)"),
    ("SMSR", f"{smsr:.1f} dB", ">= 30 dB (min.)"),
    ("Frequency at 25 °C", f"{nu25:.3f} THz", "194.200 THz (ordering code)"),
]
print(f"{'quantity':26s} {'measured':45s} datasheet")
for q, m, d in rows:
    print(f"{q:26s} {m:45s} {d}")

offset_GHz = (nu25 - 194.200) * 1e3
print(f"\nfrequency offset at 25 °C: {offset_GHz:+.0f} GHz")

# The datasheet frequency is defined at P = P_op (100 mW, ~375 mA).
# Power contained in the 25 °C spectrum (sum of the samples corrected for the
# overlap of the 500 MHz resolution bandwidth with the 156 MHz sample step):
for T, path in spectrum_files():
    if T == 25:
        nu, lam, P = load_spectrum(path)
        step_GHz = np.mean(np.diff(nu)) * 1e3
        P_spec = P.sum() * step_GHz / 0.5             # mW
I_spec = I_th + P_spec / eta_s                         # mA, from the P-I line of Task 1
print(f"power in the 25 °C spectrum ~ {P_spec:.1f} mW -> I ~ {I_spec:.0f} mA on the P-I curve "
      f"(just above threshold, far below 375 mA)")

save_result("task6", {"P_at_375mA_mW": P_at_Iop, "freq_offset_GHz": offset_GHz,
                      "P_spectrum_mW": P_spec, "I_spectrum_mA": I_spec})
