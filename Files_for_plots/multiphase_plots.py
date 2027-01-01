import pandas as pd
import matplotlib.pyplot as plt
import os
from matplotlib.ticker import FuncFormatter

# Import data from Excel
folder_path = r"C:\Users\Frida\OneDrive\DTU\4. Semester\Speciale\Simulations\RANS_multiphase_simulations\RANS_multiphase_MRF_0.24vvm\RANS_fluidflow_multiphase_MRF_0.24vvm_250rpm"

df1 = pd.read_csv(
    os.path.join(folder_path, "torque-rfile.out"), sep=r"\s+", skiprows=3, header=None
)

#df2 = pd.read_csv(
 #   os.path.join(folder_path, "degassingrate_air_run2-rfile.out"),
  #  sep=r"\s+", skiprows=3, header=None
#)

#df3 = pd.read_csv(
 #   os.path.join(folder_path, "degassingrate_air_run3-rfile.out"),
  #  sep=r"\s+", skiprows=3, header=None
#)

#df = pd.concat([df1, df2, df3], ignore_index=True)

# Remove duplicate flow times and sort chronologically
#df = df.drop_duplicates(subset=2, keep="last")
#df = df.sort_values(by=2)

# Extract data
x = df1.iloc[:, 0]
y1 = df1.iloc[:, 1].abs()

P_tot = 2*3.141593*4.166667*y1

N_P = P_tot /(997.8*(4.166667)**3*(0.166)**5)

# Figure settings
plt.rcParams["font.family"] = "arial"
plt.rcParams["font.size"] = 12

fig, ax = plt.subplots(figsize=(7, 5))

# Plot data
ax.plot(x, N_P, color="red",
     linestyle="-")

# Axis labels
ax.set_xlabel("Iteration")
ax.set_ylabel("Power number")

# Axis limits
ax.set_xlim(0, 25000)
ax.set_ylim(0, 25)


# Legend and grid
#ax.legend(frameon=False)
ax.grid(True, linestyle="--", alpha=0.3)

#degassingline = ax.axhline(y=0.00109, color="black", linestyle="--",
 #          linewidth=1.0, label="Inlet mass flow: $0.00109 kg s^{-1}$")

#ax.legend(handles=[degassingline],
 #         loc="upper right",
  #        frameon=False,
   #       fontsize=12)

plt.tight_layout()

# Save figure
plt.savefig("powernumber_MRF_0.24.png", dpi=600, bbox_inches="tight")

# Show figure
plt.show()
