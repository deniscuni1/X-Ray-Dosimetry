import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

#Data
B = np.array([0.12, 0.14, 0.16, 0.18, 0.20, 0.22, 0.23, 0.25, 0.26])  # Magnetic field (T)
alpha_0 = 0.789  #Reference angle
alpha_1 = np.array([0.816, 0.824, 0.832, 0.837, 0.842, 0.848, 0.853, 0.858, 0.861])  # Angles at each B
alpha_errors_deg = np.array([0.0055, 0.0054, 0.0060, 0.0070, 0.0055, 0.0027, 0.0054, 0.0037, 0.0037])
alpha_0_error_deg = 0.0055

#Constants
h = 6.62607015e-34  
c = 3e8              
e = 1.60218e-19      
lambda_0 = 643.8e-9
n=1.46  
eV_to_u_eV = 1e6     

#Angle conversions
alpha_1_rad = np.radians(alpha_1)
alpha_0_rad = np.radians(alpha_0)
alpha_errors_rad = np.radians(alpha_errors_deg)
alpha_0_error_rad = np.radians(alpha_0_error_deg)

#Snell’s law
beta_1 = np.arcsin(np.sin(alpha_1_rad) / n)
beta_0 = np.arcsin(np.sin(alpha_0_rad) / n)

#Relative wavelength shift
delta_lambda_rel = (1 / np.cos(beta_1)) - (1 / np.cos(beta_0))

#Energy shift 
delta_E = (h * c / lambda_0**2) * (delta_lambda_rel * lambda_0) / e * eV_to_u_eV

#Uncertainty propagation
d_beta_1 = (1 / (n * np.cos(beta_1))) * np.cos(alpha_1_rad)
d_cos_beta_1 = np.sin(beta_1) * d_beta_1
error_cos_beta_1 = np.abs(d_cos_beta_1 * alpha_errors_rad)

d_beta_0 = (1 / (n * np.cos(alpha_0_rad))) * np.cos(alpha_0_rad)
beta_0 = np.arcsin(np.sin(alpha_0_rad) / n)
d_cos_beta_0 = np.sin(beta_0) * d_beta_0
error_cos_beta_0 = np.abs(d_cos_beta_0 * alpha_0_error_rad)

error_delta_lambda_rel = np.sqrt(
    (error_cos_beta_1 / (np.cos(beta_1)**2))**2 +
    (error_cos_beta_0 / (np.cos(beta_0)**2))**2
)

error_delta_E = (h * c / lambda_0**2) * (error_delta_lambda_rel * lambda_0) / e * eV_to_u_eV

#Magnetic field uncertainty
error_B = np.full_like(B, 0.001)

#Linear fit

def linear_model(B, mu_B):
    return mu_B * B

popt, pcov = curve_fit(linear_model, B, delta_E, sigma=error_delta_E, absolute_sigma=True)
mu_B_fit = popt[0]
mu_B_err = np.sqrt(np.diag(pcov))[0]

print(f"Bohr Magneton μB = {mu_B_fit:.2f} ± {mu_B_err:.2f} µeV/T")

#Plotting the graph
plt.errorbar(B, delta_E, xerr=error_B, yerr=error_delta_E, fmt='o', capsize=5, label='With full angle errors')
plt.plot(B, linear_model(B, *popt), label=f'Fit: μB = {mu_B_fit:.2f} µeV/T')
plt.xlabel('Magnetic Field B (T)')
plt.ylabel('Energy Shift ΔE (µeV)')
plt.title('Zeeman Effect: Magnetic Field vs Energy Shift')
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()
