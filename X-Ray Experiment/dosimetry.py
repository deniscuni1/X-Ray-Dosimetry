import numpy as np
import pandas as pd


pi = np.pi
e = 1.6e-19  #electron charge (C)
phi = 33 * 1.602e-19  #ionization energy in joules
rho = 1.2  #kg/m^3
I = 7.94e-9  #A
sigma_I = 0.2e-9 

sigma_h = sigma_R = sigma_r = 0.001  # m
R = 0.029
r = 0.0055
h = 0.08

V = (1/3) * pi * h * (R**2 + R*r + r**2)
dV_dh = (1/3) * pi * (R**2 + R*r + r**2)
dV_dR = (1/3) * pi * h * (2*R + r)
dV_dr = (1/3) * pi * h * (R + 2*r)

sigma_V = np.sqrt((dV_dh * sigma_h)**2 + (dV_dR * sigma_R)**2 + (dV_dr * sigma_r)**2)

J = I / (rho * V)
dJ_dI = 1 / (rho * V)
dJ_dV = -I / (rho * V**2)
sigma_J = np.sqrt((dJ_dI * sigma_I)**2 + (dJ_dV * sigma_V)**2)

N = J / e
sigma_N = sigma_J / e

P = N * phi
sigma_P = sigma_N * phi
results = {
    "Volume (V) [m³]": V,
    "Uncertainty in Volume (σ_V) [m³]": sigma_V,
    "Ion current density (J) [A/kg]": J,
    "Uncertainty in J (σ_J) [A/kg]": sigma_J,
    "Number of ions per s/kg (N)": N,
    "Uncertainty in N (σ_N)": sigma_N,
    "Dose rate (P) [Gy/s]": P,
    "Uncertainty in Dose Rate (σ_P) [Gy/s]": sigma_P
}

print(results)
import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(10, 3))
ax.axis('tight')
ax.axis('off')

data = [
    ["Irradiated Volume (V) [m³]", f"{V:.3e}", f"± {sigma_V:.2e}"],
    ["Ion Current Density (J) [A/kg]", f"{J:.3e}", f"± {sigma_J:.2e}"],
    ["Number of Ions/sec/kg (N)", f"{N:.3e}", f"± {sigma_N:.2e}"],
    ["Dose Rate (P) [Gy/s]", f"{P:.3e}", f"± {sigma_P:.2e}"]
]

table = ax.table(cellText=data,
                colLabels=["Quantity", "Value", "Uncertainty"],
                loc='center',
                cellLoc='center',
                colColours=["#f2f2f2"]*3)

table.auto_set_font_size(False)
table.set_fontsize(10)
table.scale(1.2, 1.5)

image_path = "C:/Users/denis/Desktop/X-Ray Experiment/Dosimetry_Results_Table.png"

plt.savefig(image_path, bbox_inches='tight', dpi=300)

image_path

