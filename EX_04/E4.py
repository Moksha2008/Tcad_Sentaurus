import pandas as pd
import matplotlib.pyplot as plt

d = pd.read_csv("E4.csv").apply(pd.to_numeric, errors="coerce")

plt.plot(d.iloc[:,0], d.iloc[:,1], label="No refinement")
plt.plot(d.iloc[:,4], d.iloc[:,5], label="1 nm")
plt.plot(d.iloc[:,2], d.iloc[:,3], label="0.3 nm")
plt.xlabel("VGS (V)")
plt.ylabel("ID (A)")
plt.legend()
plt.show()

i0  = d.iloc[:,1].dropna().iloc[-1]
i1  = d.iloc[:,5].dropna().iloc[-1]
i03 = d.iloc[:,3].dropna().iloc[-1]

print("1 nm change   =", (i1 - i0) / i0 * 100, "%")
print("0.3 nm change =", (i03 - i0) / i0 * 100, "%")
