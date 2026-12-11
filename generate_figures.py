import numpy as np
import matplotlib.pyplot as plt

# Match paper font style
plt.rcParams['font.family'] = 'serif'
plt.rcParams['mathtext.fontset'] = 'cm'
plt.rcParams['axes.linewidth'] = 1.0

# Baseline constants and membrane parameters
eps_0 = 8.854e-12      # permittivity of free space (F/m)
eps_r = 3.0            # relative permittivity of lipid core
A = 1.0e-9             # membrane surface area (m^2)
d = 5.0e-9             # lipid bilayer thickness (m)

# Membrane capacitance calculations
C_m = eps_r * eps_0 * A / d   # total capacitance (F)
c_m = C_m / A                 # specific capacitance (F/m^2)

# Current and initial voltage parameters
V_0 = -0.070           # initial resting voltage (V)
I_0 = 1.0e-11          # current magnitude (A)
f = 50.0               # frequency (Hz)
omega = 2.0 * np.pi * f
T = 1.0 / f            # period (0.020 s = 20 ms)

# Print analytical values to verify numbers in the text
print(f"Total capacitance C_m    = {C_m * 1e12:.3f} pF")
print(f"Specific capacitance c_m = {c_m * 1e3:.3f} x 10^-3 F/m^2")
print(f"Constant-current slope   = {I_0 / C_m:.3f} mV/ms")
print(f"Sinusoidal amplitude     = {(I_0 / (C_m * omega)) * 1e3:.2f} mV")

# Time array over two full periods (0 to 40 ms)
t = np.linspace(0.0, 2.0 * T, 1000)
t_ms = t * 1e3

# Analytical solutions for the four current cases (in V)
V_case1 = np.full_like(t, V_0)
V_case2 = V_0 + (I_0 / C_m) * t
V_case3 = V_0 - (I_0 / C_m) * t
V_case4 = V_0 + (I_0 / (C_m * omega)) * np.sin(omega * t)
I_case4 = I_0 * np.cos(omega * t)

# Plot 1: Voltage response for all four current cases
fig, ax = plt.subplots(figsize=(7.0, 4.4))
ax.plot(t_ms, V_case1 * 1e3, label=r'Case I: $I(t) = 0$', color='#555555', ls='--', lw=1.8)
ax.plot(t_ms, V_case2 * 1e3, label=r'Case II: $I(t) = +I_0$', color='#1f77b4', lw=2.0)
ax.plot(t_ms, V_case3 * 1e3, label=r'Case III: $I(t) = -I_0$', color='#d62728', lw=2.0)
ax.plot(t_ms, V_case4 * 1e3, label=r'Case IV: $I(t) = I_0\cos(\omega t)$', color='#2ca02c', lw=2.0)

ax.set_xlabel(r'Time $t$ (ms)', fontsize=11)
ax.set_ylabel(r'Membrane Voltage $V_m(t)$ (mV)', fontsize=11)
ax.set_title('Transmembrane Voltage Response Under Four Prescribed Currents', fontsize=12)
ax.set_xlim(0, 40)
ax.grid(True, linestyle=':', alpha=0.6)
ax.legend(frameon=True, fontsize=9.5, loc='upper left')
plt.tight_layout()
plt.savefig('fig_four_cases.png', dpi=300, bbox_inches='tight', facecolor='white')
plt.close()

# Plot 2: Aligned sinusoidal current and membrane voltage
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(7.0, 5.2), sharex=True)

# Top panel: driving current I(t)
ax1.plot(t_ms, I_case4 * 1e12, color='#9E3A3A', lw=2.0)
ax1.axhline(0, color='black', lw=0.8, alpha=0.5)
ax1.set_ylabel(r'Current $I(t)$ (pA)', fontsize=11)
ax1.set_title('Sinusoidal Current Input and Phase-Lagged Voltage Response', fontsize=12)
ax1.grid(True, linestyle=':', alpha=0.6)

# Bottom panel: voltage response V_m(t)
ax2.plot(t_ms, V_case4 * 1e3, color='#1f77b4', lw=2.0)
ax2.axhline(V_0 * 1e3, color='black', lw=0.8, ls='--', alpha=0.6, label=r'$V_0 = -70.0\ \mathrm{mV}$')
ax2.set_xlabel(r'Time $t$ (ms)', fontsize=11)
ax2.set_ylabel(r'Membrane Voltage $V_m(t)$ (mV)', fontsize=11)
ax2.set_xlim(0, 40)
ax2.grid(True, linestyle=':', alpha=0.6)
ax2.legend(frameon=True, fontsize=9.5, loc='upper right')

# Quarter-period vertical reference lines (every 5 ms)
for q in [5, 10, 15, 20, 25, 30, 35]:
    ax1.axvline(q, color='gray', ls=':', lw=0.9, alpha=0.7)
    ax2.axvline(q, color='gray', ls=':', lw=0.9, alpha=0.7)

plt.tight_layout()
plt.savefig('fig_sinusoidal_response.png', dpi=300, bbox_inches='tight', facecolor='white')
plt.close()

print("Saved fig_four_cases.png and fig_sinusoidal_response.png successfully.")
