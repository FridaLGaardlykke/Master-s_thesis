from matplotlib import pyplot as plt
import pandas as pd
import numpy as np

# Import data from Fluent
file_path = r"C:\Users\Frida\OneDrive\DTU\4. Semester\Speciale\Plots_and_Figures\k_omega_cellvolume_data"

df = pd.read_csv(file_path, header=None, skiprows=1)

# Extract cell data
k = df.iloc[:, 4].to_numpy()
omega = df.iloc[:, 5].to_numpy()
cell_volume = df.iloc[:, 6].to_numpy()

# Define constants
beta_star = 0.09
rho_l = 997.8       # Liquid density [kg/m3]
N = 250 / 60       # Stirring speed [1/s]
D = 0.166         # Impeller diameter [m] 

# Calculate local energy dissipation rate
epsilon = beta_star * k * omega
l_0 = (k)**(0.5)/(beta_star*omega)
delta = cell_volume**(1/3)
resolution_ratio = l_0 / delta

fig, ax = plt.subplots(figsize=(7, 5))

plt.rcParams["font.family"] = "arial"
plt.rcParams["font.size"] = 12

ax.hist(
    resolution_ratio,
    bins=np.arange(0, 20, 0.4), color = "royalblue", alpha = 0.5,
    weights=cell_volume / np.sum(cell_volume) * 100, linewidth=0.5,
    edgecolor="black"
)

ax.axvline(x=5, color="black",
           linestyle="--", linewidth=1.2)

ax.set_xlabel(r"$l_t \Delta^{-1}$")
ax.set_ylabel("Percentage of reactor volume (%)")

plt.tight_layout()

# Save figure
plt.savefig("LESqualityratio_histogram.png", bbox_inches="tight")

plt.show()

# Number of cells satisfying the criterion
number_cells = np.sum(resolution_ratio >= 5)

# Total number of cells
total_cells = len(resolution_ratio)

# Percentage of cells
cell_percentage = number_cells / total_cells * 100

print(f"Number of cells with ratio >= 5: {number_cells}")
print(f"Percentage of cells: {cell_percentage:.2f} %")

print("Minimum resolution_ratio:", np.min(resolution_ratio))
print("Maximum resolution_ratio:", np.max(resolution_ratio))
print("Mean resolution_ratio:", np.mean(resolution_ratio))
print("Median resolution_ratio:", np.median(resolution_ratio))

print("Volume-weighted mean resolution_ratio:",
      np.average(resolution_ratio, weights=cell_volume))