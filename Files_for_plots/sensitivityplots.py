import pandas as pd
import matplotlib.pyplot as plt
import os
from matplotlib.ticker import FuncFormatter

# Import data from Excel
file_path = r"C:\Users\Frida\OneDrive\DTU\4. Semester\Speciale\Simulations\RANS_multiphase_simulations\Sensitivity_analysis_VSBSequation.xlsx"

df = pd.read_excel(file_path, sheet_name="Ark1", header=None)

# Extract data. Column B = 1, Column C = 2
x = df.iloc[3:21, 4]
y1 = df.iloc[3:21, 6]


# Figure settings
plt.rcParams["font.family"] = "arial"
plt.rcParams["font.size"] = 12

fig, ax = plt.subplots(figsize=(7, 5))

# Plot data
ax.plot(x, y1, color="red", marker="o",
     linestyle="-")

selected_times = [0.15, 0.25, 0.5, 0.75, 1]

for t in selected_times:
    idx = (x - t).abs().idxmin()

    ax.scatter(x.loc[idx], y1.loc[idx],
               color="orangered", marker="D",
               s=60, zorder=5)

line015 = ax.axvline(x=0.15, color="black",
                         linestyle="--", linewidth=1.2)

line1 = ax.axvline(x=1, color="black",
                         linestyle="--", linewidth=1.2)

# Axis labels
ax.set_xlabel("$c_1$")
ax.set_ylabel("Bubble diameter (m)")

# Axis limits
ax.set_xlim(0, 6)
ax.set_ylim(0, 0.004)


# Legend and grid
#ax.legend(frameon=False)
ax.grid(True, linestyle="--", alpha=0.3)

plt.tight_layout()

# Save figure
plt.savefig("sensitivity_1", dpi=600, bbox_inches="tight")

# Show figure
plt.show()
