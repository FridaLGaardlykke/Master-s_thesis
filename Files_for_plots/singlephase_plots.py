import pandas as pd
import matplotlib.pyplot as plt
import os
from matplotlib.ticker import FuncFormatter

# Import data from Excel
file_path = r"C:\Users\Frida\OneDrive\DTU\4. Semester\Speciale\Simulations\RANS\Optimizedmesh_RANS_Fluidflow_powernumber_mixingtime.xlsx"

df = pd.read_excel(file_path, sheet_name="Fluid_flow_simulation", header=None)

# Extract data. Column A = 0, Column B = 1
x = df.iloc[4:21, 22]
y1 = df.iloc[4:21, 25]
y2 = df.iloc[4:21, 26]
y3 = df.iloc[4:21, 27]
y4 = df.iloc[4:21, 28]
y5 = df.iloc[4:21, 21]

#P_tot_y1 = 2*3.141593*4.166667*y1
#_P_y1 = P_tot_y1 /(997.8*(4.166667)**3*(0.166)**5)
#P_tot_y2 = 2*3.141593*4.166667*y2
#N_P_y2 = P_tot_y2 /(997.8*(4.166667)**3*(0.166)**5)
#P_tot_y3 = 2*3.141593*4.166667*y3
#N_P_y3 = P_tot_y3 /(997.8*(4.166667)**3*(0.166)**5)
#P_tot_y4 = 2*3.141593*4.166667*y4
#N_P_y4 = P_tot_y4 /(997.8*(4.166667)**3*(0.166)**5)
#P_tot_y5 = 2*3.141593*4.166667*y5
#N_P_y5 = P_tot_y5 /(997.8*(4.166667)**3*(0.166)**5)

# Figure settings
plt.rcParams["font.family"] = "arial"
plt.rcParams["font.size"] = 12

fig, ax = plt.subplots(figsize=(7, 5))

# Plot data
ax.plot(x, y1, color="darkred", marker = "o",
     linestyle="-", label = "Bottom impeller")
ax.plot(x, y2, color="chocolate",marker = "o",
       linestyle="-", label="Mid bottom impeller")

ax.plot(x, y3, color="darkorange", marker = "o",
        linestyle="-", label="Mid top impeller")
ax.plot(x, y4, color="gold", marker = "o",
     linestyle="-", label = "Top impeller")
ax.plot(x, y5, color="red", marker = "o",
       linestyle="-", label="Sum of all impellers")



# Axis labels
ax.set_xlabel("Flowtime (s)")
ax.set_ylabel("Torque ($Nm$)")

# Axis limits
ax.set_xlim(0, 8)
ax.set_ylim(0, 9)


ax.legend(frameon=False)



# Legend for monitor points
legend1 = ax.legend(loc="center",
                    bbox_to_anchor=(0.8, 0.5),
                    frameon=False,
                    fontsize=9)

# Keep the first legend
ax.add_artist(legend1)


# Legend and grid
#ax.legend(frameon=False)
ax.grid(True, linestyle="--", alpha=0.3)

plt.tight_layout()

# Save figure
plt.savefig("RANS_torqueperzone", dpi=600, bbox_inches="tight")

# Show figure
plt.show()
