import pandas as pd
import matplotlib.pyplot as plt
import os
from matplotlib.ticker import FuncFormatter

# Import data from Excel
file_path = r"C:\Users\Frida\OneDrive\DTU\4. Semester\Speciale\Plots_and_Figures\kLaplots.xlsx"

df = pd.read_excel(file_path, sheet_name="kLaplots", header=None)

# Extract data. Column B = 1, Column C = 2
x1 = df.iloc[1:6, 33]
y1 = df.iloc[1:6, 32]
x2 = df.iloc[1:6, 34]
y2 = df.iloc[1:6, 37]
x3 = df.iloc[1:6, 35]
#y3 = df.iloc[2:7, 10]
x4 = df.iloc[1:6, 36]
#y4 = df.iloc[2:7, 14]
x5 = df.iloc[1:6, 38]
#y5 = df.iloc[2:7, 18]


# Figure settings
plt.rcParams["font.family"] = "arial"
plt.rcParams["font.size"] = 12

fig, ax = plt.subplots(figsize=(7, 5))

# Plot data
ax.scatter(x1, y1, color="darkred", marker="o", label = "Moo-Young and Blanch (Rushton turbine)")
ax.scatter(x2, y1, color="red", marker="o", label = "Linek et. al")
ax.scatter(x3, y1, color="darkorange", marker="o", label = "Van't Riet")
ax.scatter(x4, y1, color="gold", marker="o", label = "Moo-Young and Blanch (various agitators)")
ax.plot(x5, y2, color="black",
     linestyle="-")

# Axis labels
ax.set_xlabel("$k_La$ correlation ($h^{-1}$)")
ax.set_ylabel("$k_La$ CFD ($h^{-1}$)")

# Axis limits
ax.set_xlim(0, 120)
ax.set_ylim(0, 120)


# Legend and grid
ax.legend(frameon=False)
ax.grid(True, linestyle="--", alpha=0.3)

plt.tight_layout()

# Save figure
plt.savefig("kLa_correlation_CFD_0.24.png", dpi=600, bbox_inches="tight")

# Show figure
plt.show()