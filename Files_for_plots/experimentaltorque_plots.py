import pandas as pd
import matplotlib.pyplot as plt
import os
from matplotlib.ticker import FuncFormatter

# Import data from Excel
file_path = r"C:\Users\Frida\OneDrive\DTU\4. Semester\Speciale\Pilot plant experiments\Pilot_plant_experiments.xlsx"

df = pd.read_excel(file_path, sheet_name="Torque", header=None)

# Extract data. Column B = 1, Column C = 2
x1 = df.iloc[3:, 74]
y1 = df.iloc[3:, 73]

x2 = df.iloc[3:, 78]
y2 = df.iloc[3:, 77]

x3 = df.iloc[3:, 0]
y3 = df.iloc[3:, 62]

#y2 = df.iloc[4:21, 26]
#y3 = df.iloc[4:21, 27]
#y4 = df.iloc[4:21, 28]

x1 = pd.to_numeric(x1, errors="coerce")
y1 = pd.to_numeric(y1, errors="coerce")

x2 = pd.to_numeric(x2, errors="coerce")
y2 = pd.to_numeric(y2, errors="coerce")

x3 = pd.to_numeric(x3, errors="coerce")
y3 = pd.to_numeric(y3, errors="coerce")

# Remove empty and invalid rows separately
RANS = pd.DataFrame({"Time": x1, "Torque": y1}).dropna()
LES = pd.DataFrame({"Time": x2, "Torque": y2}).dropna()
exp = pd.DataFrame({"Time": x3, "Torque": y3}).dropna()


# Figure settings
plt.rcParams["font.family"] = "arial"
plt.rcParams["font.size"] = 12

fig, ax = plt.subplots(figsize=(7, 5))

# Plot data
ax.plot(RANS["Time"], RANS["Torque"],
        color="red", linestyle="-",
        linewidth=1.5, label="RANS")

ax.plot(LES["Time"], LES["Torque"],
        color="darkorange", linestyle="-",
        linewidth=1.5, label="LES")

# Plot experimental data
ax.plot(exp["Time"], exp["Torque"],
        color="gold", linestyle="-",
        linewidth=1.5, alpha=0.8,
        label="Experimental")
#ax.plot(x, y2, color="red", marker="o",
 #      linestyle="-", label="Mid bottom impeller")

#ax.plot(x, y3, color="darkorange", marker="o",
 #       linestyle="-", label="Mid top impeller")

#ax.plot(x, y4, color="gold", marker="o",
 #       linestyle="-", label="Top impeller")


# Axis labels
ax.set_xlabel("Flowtime (s)")
ax.set_ylabel("Torque ($Nm$)")

# Axis limits
ax.set_xlim(0, 18)
ax.set_ylim(0, 12)


ax.legend(frameon=False)


# Legend and grid
#ax.legend(frameon=False)
ax.grid(True, linestyle="--", alpha=0.3)

plt.tight_layout()

# Save figure
plt.savefig("Torque_experimentalCFD.png", dpi=600, bbox_inches="tight")

# Show figure
plt.show()
