import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# read data
df = pd.read_csv("E5.csv")

vg1 = df.iloc[:, 2].to_numpy()   # VDS = 0.05 V
id1 = df.iloc[:, 3].to_numpy()
vg2 = df.iloc[:, 0].to_numpy()   # VDS = 0.40 V
id2 = df.iloc[:, 1].to_numpy()

# VTH: draw tangent at the point of maximum slope (gm), find where it hits Id = 0
gm1 = np.gradient(id1, vg1)
k1 = np.argmax(gm1)
vth1 = vg1[k1] - id1[k1] / gm1[k1]

gm2 = np.gradient(id2, vg2)
k2 = np.argmax(gm2)
vth2 = vg2[k2] - id2[k2] / gm2[k2]

# Subthreshold slope: SS = 1 / (steepest slope of log10(Id) vs Vg), in mV/dec
s1 = np.gradient(np.log10(id1), vg1)
s2 = np.gradient(np.log10(id2), vg2)
ss1 = 1000 / np.max(s1)
ss2 = 1000 / np.max(s2)

print("VDS = 0.05 V: VTH =", round(vth1, 3), "V, SS =", round(ss1, 1), "mV/dec")
print("VDS = 0.40 V: VTH =", round(vth2, 3), "V, SS =", round(ss2, 1), "mV/dec")

# linear plot
plt.figure()
plt.plot(vg1, id1, label="VDS = 0.05 V")
plt.plot(vg2, id2, label="VDS = 0.40 V")
plt.xlabel("VGS (V)")
plt.ylabel("ID (A)")
plt.title("Linear")
plt.legend()
plt.grid(True)
plt.savefig("E5_linear.png", dpi=300)

# log plot
plt.figure()
plt.semilogy(vg1, id1, label="VDS = 0.05 V")
plt.semilogy(vg2, id2, label="VDS = 0.40 V")
plt.xlabel("VGS (V)")
plt.ylabel("ID (A)")
plt.title("Logarithmic")
plt.legend()
plt.grid(True)
plt.savefig("E5_log.png", dpi=300)

plt.show()
