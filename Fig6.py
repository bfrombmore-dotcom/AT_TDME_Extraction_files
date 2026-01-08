import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

# ============================================================
# Rydberg–Ritz Quantum Defect Fit for nD3/2 and nD5/2
# Based on Mack et al. (Phys. Rev. A 83, 052515)
# ============================================================

# ---------------------------
# Load Mack data from .npz files
# ---------------------------
w = np.load('32_xy_vals.npz')
v = np.load('52_xy_vals.npz')

n_data_32, defect_data_32 = w['d32x'], w['d32y']
n_data_52, defect_data_52 = v['d52x'], v['d52y']

# ---------------------------
# Define Rydberg–Ritz formula
# ---------------------------
def rydberg_ritz(n, a, b, c):
    return a + b / ((n - a)**2) + c / ((n - a)**4)

# ---------------------------
# Fit nD3/2 data
# ---------------------------
initial_guess = [1.34, -0.59, -1.51]  # Rydberg Atoms by T. Gallagher Table 16.2 p.353
popt_D32, pcov_D32 = curve_fit(rydberg_ritz, n_data_32, defect_data_32, p0=initial_guess)

# Generate fit curve for D3/2
n_fit_32 = np.linspace(min(n_data_32), max(n_data_32) + 5, 500)
defect_fit_32 = rydberg_ritz(n_fit_32, *popt_D32)

# Plot D3/2
plt.figure(figsize=(10, 6))
plt.rcParams.update({'font.family': 'serif', 'font.size': 14})
plt.plot(n_data_32, defect_data_32, 'r.', markersize=20, alpha=0.5,
         label=r'$nD_{3/2}$ defect data from Mack et al. (Phys. Rev. A 83, 052515)')
plt.plot(n_fit_32, defect_fit_32, 'b-', label='Rydberg–Ritz Fit', lw=1.5)
plt.xlabel('Principal Quantum Number $n$')
plt.ylabel('Quantum Defect $\\delta(n)$')
plt.legend(loc='lower right', frameon=False)
plt.grid(True, linestyle='--', alpha=0.5)
plt.tight_layout()
# plt.savefig("d32_defect_fit.png", dpi=300)
# plt.savefig("d32_defect_fit.pdf")

# Print fitted equation for D3/2
equation_D32 = (
    f"δ(n) = {popt_D32[0]:.6f} + {popt_D32[1]:.6f}/(n - {popt_D32[0]:.6f})² "
    f"+ {popt_D32[2]:.6f}/(n - {popt_D32[0]:.6f})⁴"
)
print("\nFitted Rydberg–Ritz Equation for nD_{3/2}:")
print(equation_D32)
print("\nFit Parameters:")
print(f"a = {popt_D32[0]:.6f}")
print(f"b = {popt_D32[1]:.6f}")
print(f"c = {popt_D32[2]:.6f}")

# ---------------------------
# Fit nD5/2 data
# ---------------------------
popt_D52, pcov_D52 = curve_fit(rydberg_ritz, n_data_52, defect_data_52, p0=initial_guess)

# Generate fit curve for D5/2
n_fit_52 = np.linspace(min(n_data_52), max(n_data_52) + 5, 500)
defect_fit_52 = rydberg_ritz(n_fit_52, *popt_D52)

# Plot D5/2
plt.figure(figsize=(10, 6))
plt.rcParams.update({'font.family': 'serif', 'font.size': 14})
plt.plot(n_data_52, defect_data_52, 'r.', markersize=20, alpha=0.5,
         label=r'$nD_{5/2}$ defect data from Mack et al. (Phys. Rev. A 83, 052515)')
plt.plot(n_fit_52, defect_fit_52, 'b-', label='Rydberg–Ritz Fit', lw=1.5)
plt.xlabel('Principal Quantum Number $n$')
plt.ylabel('Quantum Defect $\\delta(n)$')
plt.legend(loc='lower right', frameon=False)
plt.grid(True, linestyle='--', alpha=0.5)
plt.tight_layout()
# plt.savefig("d52_defect_fit.png", dpi=300)
# plt.savefig("d52_defect_fit.pdf")

# Print fitted equation for D5/2
equation_D52 = (
    f"δ(n) = {popt_D52[0]:.6f} + {popt_D52[1]:.6f}/(n - {popt_D52[0]:.6f})² "
    f"+ {popt_D52[2]:.6f}/(n - {popt_D52[0]:.6f})⁴"
)
print("\nFitted Rydberg–Ritz Equation for nD_{5/2}:")
print(equation_D52)
print("\nFit Parameters:")
print(f"a = {popt_D52[0]:.6f}")
print(f"b = {popt_D52[1]:.6f}")
print(f"c = {popt_D52[2]:.6f}")
