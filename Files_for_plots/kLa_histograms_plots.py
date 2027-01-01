import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import StrMethodFormatter
import numpy as np

# Import data
file_path1= r"C:\Users\Frida\OneDrive\DTU\4. Semester\Speciale\Plots_and_Figures\kLa_histograms\hybridkLacalculation_kLavalues_cellvolume"
file_path2= r"C:\Users\Frida\OneDrive\DTU\4. Semester\Speciale\Plots_and_Figures\kLa_histograms\kLa_db_data_VSBS_0.76_cellvolume"

df1 = pd.read_csv(
    file_path1,
    sep=",",
    skipinitialspace=True
)
df2 = pd.read_csv(
    file_path2,
    sep=",",
    skipinitialspace=True
)

# Extract kLa values
kla_CSBS = df1["udm-0"]
kla_VSBS = df2["udm-1"]

# Extract cell volume from the column after udm-1
cell_volume = df1.iloc[:, df1.columns.get_loc("udm-1") + 1]

# Calculate total volume
total_volume = cell_volume.sum()

# Calculate volume weights in percentage
weights = 100 * cell_volume / total_volume


# Figure settings
plt.rcParams["font.family"] = "arial"
plt.rcParams["font.size"] = 12

fig, ax = plt.subplots(figsize=(7, 5))

bins = np.arange(0, 11100 + 50, 12.5)

# Histogram
ax.hist(kla_CSBS, bins=bins, edgecolor="black",
        color="red", alpha=0.5,linewidth=0.5,
        label="CSBS")

ax.hist(kla_VSBS, bins=bins, edgecolor="black",
        color="royalblue", alpha=0.5, linewidth=0.5,
        label="VSBS")


# Axis labels
ax.set_xlabel(r"$k_La$ (h$^{-1}$)")
ax.set_ylabel("Number of cells")

# Axis limits
ax.set_xlim(0, 1000)
ax.set_ylim(bottom=0)

# Avoid scientific notation on y-axis
ax.yaxis.set_major_formatter(StrMethodFormatter("{x:,.0f}"))

# Grid
ax.legend(loc="upper right", frameon=False)
ax.grid(True, linestyle="--", alpha=0.3)
ax.set_axisbelow(True)

plt.tight_layout()

# Save figure
plt.savefig("kladistribution_CSBSVSBS_novolume_0.76.png", bbox_inches="tight")

plt.show()

