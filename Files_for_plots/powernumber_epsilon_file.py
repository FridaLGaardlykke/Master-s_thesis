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

# Calculate total reactor volume
V_total = np.sum(cell_volume)

# Volume integration of epsilon
epsilon_integral = np.sum(epsilon * cell_volume)
k_integral = np.sum(k * cell_volume)

# Volume-weighted average of epsilon
epsilon_average = epsilon_integral / V_total
k_average = k_integral / V_total

# Calculate dissipated power
P_epsilon = rho_l * epsilon_integral

# Calculate power number
Np_epsilon = P_epsilon / (rho_l * N**3 * D**5)

# Print results
#print(f"Number of cells: {len(df):,}")
#print(f"Total reactor volume: {V_total:.6f} m3")
#print(f"Total reactor volume: {V_total * 1000:.2f} L")
#print(f"Volume-weighted epsilon: {epsilon_average:.6f} m2/s3")
#print(f"Volume-weighted k: {k_average:.6f} m2/s2")
#print(f"Volume integral of epsilon: {epsilon_integral:.6e} m5/s3")
#print(f"Dissipated power: {P_epsilon:.4f} W")
#print(f"Power number from epsilon: {Np_epsilon:.4f}")

