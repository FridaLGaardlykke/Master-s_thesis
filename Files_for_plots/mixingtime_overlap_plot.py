import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import os
from matplotlib.ticker import FuncFormatter

# Import data from Excel
file_path1 = r"C:\Users\Frida\OneDrive\DTU\4. Semester\Speciale\Simulations\LES\LES_Fluidflow_powernumber_mixingtime.xlsx"
file_path2 = r"C:\Users\Frida\OneDrive\DTU\4. Semester\Speciale\Simulations\RANS\Optimizedmesh_RANS_Fluidflow_powernumber_mixingtime.xlsx"

dfLES = pd.read_excel(file_path1, sheet_name="LES_mixingtime_average", header=None)
dfRANS = pd.read_excel(file_path2, sheet_name="Mixingtime", header=None)

# Extract LES data
x_LES = pd.to_numeric(dfLES.iloc[6:600, 30], errors="coerce").to_numpy(dtype=float)
y1 = pd.to_numeric(dfLES.iloc[6:600, 32], errors="coerce")
y2 = pd.to_numeric(dfLES.iloc[6:600, 31], errors="coerce")
y3 = pd.to_numeric(dfLES.iloc[6:600, 34], errors="coerce")
y4 = pd.to_numeric(dfLES.iloc[6:600, 33], errors="coerce")
y5 = pd.to_numeric(dfLES.iloc[6:600, 35], errors="coerce")
y6 = pd.to_numeric(dfLES.iloc[6:600, 36], errors="coerce")
y7 = pd.to_numeric(dfLES.iloc[6:600, 37], errors="coerce")
y8 = pd.to_numeric(dfLES.iloc[6:600, 38], errors="coerce")

#extract RANS data
x_RANS = pd.to_numeric(dfRANS.iloc[5:300, 10], errors="coerce").to_numpy(dtype=float)
y9 = pd.to_numeric(dfRANS.iloc[5:300, 2], errors="coerce")
y10 = pd.to_numeric(dfRANS.iloc[5:300, 1], errors="coerce")
y11 = pd.to_numeric(dfRANS.iloc[5:300, 4], errors="coerce")
y12 = pd.to_numeric(dfRANS.iloc[5:300, 3], errors="coerce")
y13 = pd.to_numeric(dfRANS.iloc[5:300, 5], errors="coerce")
y14 = pd.to_numeric(dfRANS.iloc[5:300, 6], errors="coerce")
y15 = pd.to_numeric(dfRANS.iloc[5:300, 7], errors="coerce")
y16 = pd.to_numeric(dfRANS.iloc[5:300, 8], errors="coerce")

# Combine all LES monitor points
LES = np.column_stack([y1, y2, y3, y4, y5, y6, y7, y8])
RANS = np.column_stack([y9, y10, y11, y12, y13, y14, y15, y16]).astype(float)

valid_LES = np.isfinite(x_LES) & np.isfinite(LES).all(axis=1)

print("Number of removed rows:", np.sum(~valid_LES))

x_LES = x_LES[valid_LES]
LES = LES[valid_LES]

valid_RANS = np.isfinite(x_RANS) & np.isfinite(RANS).all(axis=1)

print("Number of removed rows:", np.sum(~valid_LES))

x_RANS = x_RANS[valid_RANS]
RANS = RANS[valid_RANS]

# Calculate minimum and maximum at each time step
LES_min = np.min(LES, axis=1)
LES_max = np.max(LES, axis=1)

RANS_min = np.min(RANS, axis=1)
RANS_max = np.max(RANS, axis=1)

# Figure settings
plt.rcParams["font.family"] = "arial"
plt.rcParams["font.size"] = 12

fig, ax = plt.subplots(figsize=(7, 5))

# Plot LES envelope
ax.fill_between(
    x_LES, LES_min, LES_max,
    facecolor="royalblue",
    edgecolor="royalblue",
    alpha=0.3,
    linewidth=1.0,
    label="LES"
)

# Plot minimum and maximum boundaries
ax.plot(x_LES, LES_min, color="royalblue", linewidth=0.8)
ax.plot(x_LES, LES_max, color="royalblue", linewidth=0.8)

# Plot RANS envelope
ax.fill_between(
    x_RANS, RANS_min, RANS_max,
    facecolor="red",
    edgecolor="red",
    alpha=0.3,
    linewidth=1.0,
    label="RANS"
)

# Plot minimum and maximum boundaries
ax.plot(x_RANS, RANS_min, color="red", linewidth=0.8)
ax.plot(x_RANS, RANS_max, color="red", linewidth=0.8)

# Axis labels
ax.set_xlabel("Flowtime (s)")
ax.set_ylabel("Normalized tracer mass fraction")

# Axis limits
ax.set_xlim(0, 150)
ax.set_ylim(0, 2)

# Horizontal lines indicating the ±5% mixing criterion
ax.axhline(y=0.95, color="black", linestyle="-",
           linewidth=1.0)

ax.axhline(y=1.05, color="black", linestyle="-",
           linewidth=1.0)

# Vertical line indicating mixing time
ax.axvline(x=106.5, color="red",
           linestyle="--", linewidth=1.2)

ax.axvline(x=118.25, color="royalblue",
           linestyle="--", linewidth=1.2)

# Legend and grid
ax.legend(loc="upper right", frameon=False, fontsize=11)
ax.grid(True, linestyle="--", alpha=0.3)
ax.set_axisbelow(True)

plt.tight_layout()

# Save figure
plt.savefig("LESRANS_mixingtime_envelope", dpi=600,
            bbox_inches="tight")

# Show figure
plt.show()