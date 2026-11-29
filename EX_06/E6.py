import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("E6.csv")

vd1, id1 = df.iloc[:, 0].to_numpy(), df.iloc[:, 1].to_numpy()   # VGS = 0.3 V
vd2, id2 = df.iloc[:, 2].to_numpy(), df.iloc[:, 3].to_numpy()   # VGS = 0.6 V
vd3, id3 = df.iloc[:, 4].to_numpy(), df.iloc[:, 5].to_numpy()   # VGS = 0.9 V
vd4, id4 = df.iloc[:, 6].to_numpy(), df.iloc[:, 7].to_numpy()   # VGS = 1.5 V

# output conductance gd = dID/dVDS
gd1 = np.gradient(id1, vd1)
gd2 = np.gradient(id2, vd2)
gd3 = np.gradient(id3, vd3)
gd4 = np.gradient(id4, vd4)

# ID-VDS plot
plt.figure()
plt.plot(vd1, id1, label="VGS = 0.3 V")
plt.plot(vd2, id2, label="VGS = 0.6 V")
plt.plot(vd3, id3, label="VGS = 0.9 V")
plt.plot(vd4, id4, label="VGS = 1.5 V")
plt.xlabel("VDS (V)")
plt.ylabel("ID (A/um)")
plt.title("Output characteristics")
plt.legend()
plt.grid(True)
plt.savefig("E6_id_vds.png", dpi=300)

# gd-VDS plot
plt.figure()
plt.plot(vd1, gd1, label="VGS = 0.3 V")
plt.plot(vd2, gd2, label="VGS = 0.6 V")
plt.plot(vd3, gd3, label="VGS = 0.9 V")
plt.plot(vd4, gd4, label="VGS = 1.5 V")
plt.xlabel("VDS (V)")
plt.ylabel("gd (S/um)")
plt.title("Output conductance")
plt.legend()
plt.grid(True)
plt.savefig("E6_gd_vds.png", dpi=300)

# ro = 1/gd at the last point (saturation) for VGS = 1.5 V
# current is in A/um, so 1/gd is in Ohm*um. Divide by 1000 for kOhm*um
ro = 1 / gd4[-1] / 1000
print("ro at VGS = 1.5 V =", round(ro, 2), "kOhm*um")

plt.show()
