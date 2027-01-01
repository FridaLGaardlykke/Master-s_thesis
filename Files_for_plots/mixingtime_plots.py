import pandas as pd
import matplotlib.pyplot as plt
import os
from matplotlib.ticker import FuncFormatter

# Import data from Excel
file_path = r"C:\Users\Frida\OneDrive\DTU\4. Semester\Speciale\Simulations\LES\LES_Fluidflow_powernumber_mixingtime.xlsx"

df = pd.read_excel(file_path, sheet_name="LES_fluidflow_run5", header=None)

# Extract data. Column B = 1, Column C = 2
x = df.iloc[7:600, 56]
y1 = df.iloc[7:600, 58]
y2 = df.iloc[7:600, 57]
y3 = df.iloc[7:600, 60]
y4 = df.iloc[7:600, 59]
y5 = df.iloc[7:600, 61]
y6 = df.iloc[7:600, 62]
y7 = df.iloc[7:600, 63]
y8 = df.iloc[7:600, 64]


# Figure settings
plt.rcParams["font.family"] = "arial"
plt.rcParams["font.size"] = 12

fig, ax = plt.subplots(figsize=(7, 5))

# Plot data
ax.plot(x, y1, color="orange",
     linestyle="-", label = "Very bottom monitor point")
ax.plot(x, y2, color="red",
       linestyle="-", label="Bottom monitor point")

ax.plot(x, y3, color="deeppink",
        linestyle="-", label="Mid bottom monitor point")

ax.plot(x, y4, color="purple",
        linestyle="-", label="Mid monitor point")
ax.plot(x, y5, color="steelblue",
     linestyle="-", label = "Mid top monitorpoint")
ax.plot(x, y6, color="deepskyblue",
       linestyle="-", label="Top monitor point")

ax.plot(x, y7, color="forestgreen",
        linestyle="-", label="Very top monitor point")

ax.plot(x, y8, color="teal",
        linestyle="-", label="Near liquid height monitor point")


# Axis labels
ax.set_xlabel("Flowtime (s)")
ax.set_ylabel("Normalized tracer mass fraction")

# Axis limits
ax.set_xlim(0, 150)
ax.set_ylim(0, 2)


ax.legend(frameon=False)


# Horizontal lines indicating the ±5% mixing criterion
ax.axhline(y=0.95, color="black", linestyle="-",
           linewidth=1.0)

ax.axhline(y=1.05, color="black", linestyle="-",
           linewidth=1.0)

# Legend for monitor points
legend1 = ax.legend(loc="center",
                    bbox_to_anchor=(0.68, 0.80),
                    frameon=False,
                    fontsize=9)

# Keep the first legend
ax.add_artist(legend1)

# Vertical line indicating mixing time
mixing_line = ax.axvline(x=131, color="black",
                         linestyle="--", linewidth=1.2,
                         label=r"$t_{95} = 131$ s")

# Separate legend for mixing time
ax.legend(handles=[mixing_line],
          loc="center",
          bbox_to_anchor=(0.76, 0.575),
          frameon=False,
          fontsize=11)

# Legend and grid
#ax.legend(frameon=False)
ax.grid(True, linestyle="--", alpha=0.3)

plt.tight_layout()

# Save figure
plt.savefig("LES_mixingtime_run5", dpi=600, bbox_inches="tight")

# Show figure
plt.show()
