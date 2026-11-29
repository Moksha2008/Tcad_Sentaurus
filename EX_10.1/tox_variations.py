import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# 1. Read the four CSV files
df_idvg_5nm = pd.read_csv("5nm_idvg.csv")
df_idvg_625 = pd.read_csv("6.25nm_idvg.csv")
df_idvd_5nm = pd.read_csv("5nm_idvd_bv.csv")
df_idvd_625 = pd.read_csv("6.25nm_idvd_bv.csv")

# Select columns by header name; .to_numpy() converts a pandas column into a NumPy array
vg_5nm = df_idvg_5nm["gate InnerVoltage"].to_numpy()
id_5nm = df_idvg_5nm["drain TotalCurrent"].to_numpy()

vg_625 = df_idvg_625["gate InnerVoltage"].to_numpy()
id_625 = df_idvg_625["drain TotalCurrent"].to_numpy()

vd_5nm = df_idvd_5nm["drain InnerVoltage"].to_numpy()
id_bv_5nm = df_idvd_5nm["drain TotalCurrent"].to_numpy()

vd_625 = df_idvd_625["drain InnerVoltage"].to_numpy()
id_bv_625 = df_idvd_625["drain TotalCurrent"].to_numpy()

# 2. Extract ID_off (at VGS ~ 0 V), ID_on (at VGS = 1.5 V), and VTH (linear extrapolation)
id_off_5nm = id_5nm[0]              # [0] picks the first point (VGS = 0.015 V)
id_on_5nm = id_5nm[-1]              # [-1] picks the last point (VGS = 1.5 V)
gm_5nm = np.gradient(id_5nm, vg_5nm)
k1 = gm_5nm.argmax()                # .argmax() finds the index of peak gm
m1, b1 = np.polyfit(vg_5nm[k1 - 2: k1 + 3], id_5nm[k1 - 2: k1 + 3], 1)
vth_5nm = -b1 / m1

id_off_625 = id_625[0]
id_on_625 = id_625[-1]
gm_625 = np.gradient(id_625, vg_625)
k2 = gm_625.argmax()
m2, b2 = np.polyfit(vg_625[k2 - 2: k2 + 3], id_625[k2 - 2: k2 + 3], 1)
vth_625 = -b2 / m2

# 3. Extract Breakdown Voltage V_breakdown
# [id >= 1e-6][0] picks the first VDS where drain current reaches 1e-6 A/um
vbr_5nm = vd_5nm[id_bv_5nm >= 1e-6][0]
vbr_625 = vd_625[id_bv_625 >= 1e-6][0]

print(
    f"tox = 5.00 nm \n ID_off = {id_off_5nm*1e6:.3f} uA/um \n ID_on = {id_on_5nm*1e6:.2f} uA/um \n VTH = {vth_5nm:.3f} V \n Vbr = {vbr_5nm:.3f} V")
print(
    f"tox = 6.25 nm \n ID_off = {id_off_625*1e6:.3f} uA/um \n ID_on = {id_on_625*1e6:.2f} uA/um \n VTH = {vth_625:.3f} V \n Vbr = {vbr_625:.3f} V")

# 4. Superimpose ID-VGS and ID-VDS curves
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))

# ID-VGS overlay
ax1.plot(vg_5nm, id_5nm * 1e6, label="tox = 5.00 nm (default)")
ax1.plot(vg_625, id_625 * 1e6, "--", label="tox = 6.25 nm (n = 27)")
ax1.set_xlabel("VGS (V)")
ax1.set_ylabel("ID (uA/um)")
ax1.set_title("ID-VGS: tox Variation (n = 27)")
ax1.legend()
ax1.grid(True)

# ID-VDS breakdown overlay
ax2.plot(vd_5nm, id_bv_5nm * 1e3, label="tox = 5.00 nm (default)")
ax2.plot(vd_625, id_bv_625 * 1e3, "--", label="tox = 6.25 nm (n = 27)")
# stops the y-axis at 20 mA/um so the breakdown knee is clearly visible
ax2.set_ylim(0, 20)
ax2.set_xlabel("VDS (V)")
ax2.set_ylabel("ID (mA/um)")
ax2.set_title("ID-VDS (Breakdown): tox Variation (n = 27)")
ax2.legend()
ax2.grid(True)

# adjusts spacing so subplot labels do not overlap
plt.tight_layout()
plt.savefig("E10_tox_6.25nm.png", dpi=300)
plt.show()
