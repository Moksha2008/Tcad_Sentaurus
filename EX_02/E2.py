import pandas as pd
import matplotlib.pyplot as plt

# Read CSV file
data = pd.read_csv("E2.csv")

# Extract X position and doping concentration
x = data.iloc[:, 0]
doping = data.iloc[:, 1]

# Peak doping
peak_doping = doping.max()
peak_position = x[doping.idxmax()]

# Print results
print("Peak Doping:", peak_doping, "cm^-3")
print("Position of Peak Doping:", peak_position, "um")
