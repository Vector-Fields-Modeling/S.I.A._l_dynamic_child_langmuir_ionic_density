import numpy as np
import matplotlib.pyplot as plt

# =============================================================================
# 1. EXACT PHYSICAL PARAMETERS (Section 11.3 - 11.5)
# =============================================================================
eps_0 = 8.8541878e-12         # Permittivity of free space (F/m)
q_e = 1.60217663e-19          # Singly-ionized Tungsten charge (C)
m_W = 3.0526e-25              # Tungsten ion mass (kg)

V0 = 50000.0                  # Initial potential difference (V)
d = 0.0016315                 # Inter-electrode separation (m)
c_exp = 4252.0                # Adiabatic plasma expansion velocity (m/s)
A_plasma = 3.5e-4             # Plasma torch cross-sectional area (m^2)
C_filter = 100.0e-12          # Leyden jar filter capacitance (F)

# =============================================================================
# 2. COUPLED ANALYTICAL MODEL (Equations S. I. 62, S. I. 65, and S. I. 66)
# =============================================================================
t_transit_s = d / c_exp       # Critical transit time (~383.7 ns)
t_ns = np.linspace(0.0, 400.0, 1200)
t_s = t_ns * 1e-9

J_cl = np.zeros_like(t_s)
mask_active = t_s < t_transit_s

t_act = t_s[mask_active]
d_eff = d - c_exp * t_act     # Eq. (S. I. 62)

# Child-Langmuir prefactor K_CL
K_cl = (4.0 / 9.0) * eps_0 * np.sqrt(2.0 * q_e / m_W)

# Coupled potential decay Eq. (S. I. 66)
term_V = (1.0 / np.sqrt(V0)) + 0.5 * (A_plasma / C_filter) * K_cl * (t_act / (d * d_eff))
V_t = term_V**(-2.0)

# Dynamic Child-Langmuir current density Eq. (S. I. 65)
J_cl[mask_active] = K_cl * (V_t**1.5) / (d_eff**2.0)

idx_peak = int(np.argmax(J_cl))
t_peak_ns = float(t_ns[idx_peak])
J_peak_val = float(J_cl[idx_peak])
J_init_val = float(J_cl[0])

print(f"Initial J_CL(0) [Eq. S. I. 63]:        {J_init_val:.2f} A/m^2")
print(f"Dynamic Peak J_CL(325 ns) [Eq. 67]:   {J_peak_val:.2f} A/m^2 at t = {t_peak_ns:.1f} ns")

# =============================================================================
# 3. FIGURE GENERATION (100 DPI Print Quality)
# =============================================================================
plt.rcParams['savefig.dpi'] = 300
fig, ax = plt.subplots(figsize=(8.8, 5.0), dpi=100)

ax.plot(t_ns, J_cl / 1e3, color='#00239c', linewidth=2.3,
        label=r'Dynamic Child-Langmuir Density $J_{CL,\mathrm{ionic}}(t)$ (Eqs. S. I. 65–66)')

ax.scatter([0.0], [J_init_val / 1e3], color='#2a9d8f', s=55, zorder=5,
           label=f'Initial Threshold $J_{{CL}}(0) = {J_init_val:,.2f}\\ \\mathrm{{A/m^2}}$ (Eq. S. I. 63)')
ax.scatter([t_peak_ns], [J_peak_val / 1e3], color='#d62728', s=65, zorder=6,
           label=f'Dynamic Zenith $J_{{CL}}({t_peak_ns:.0f}\\ \\mathrm{{ns}}) \\approx {J_peak_val:,.0f}\\ \\mathrm{{A/m^2}}$ (Eq. S. I. 67)')

ax.axvline(383.0, color='black', linestyle='--', linewidth=1.4,
           label=r'Anodic Impact / Transit Collapse ($\tau = 383$ ns)')

ax.annotate(f'Zenith: {J_peak_val/1e3:.2f} kA/m$^2$\n($I_{{max}} \\approx 22$ A at $t = {t_peak_ns:.0f}$ ns)',
            xy=(t_peak_ns, J_peak_val / 1e3), xytext=(255, 36),
            arrowprops=dict(arrowstyle='->', color='#d62728', lw=1.2),
            fontsize=8.8, weight='bold', color='#b5171e',
            bbox=dict(boxstyle='round,pad=0.35', facecolor='#fff5f5', edgecolor='#d62728', alpha=0.95))

ax.annotate(f'Baseline ($t=0$):\n{J_init_val/1e3:.2f} kA/m$^2$ ($5.93$ A)',
            xy=(0.0, J_init_val / 1e3), xytext=(32, 11),
            arrowprops=dict(arrowstyle='->', color='#2a9d8f', lw=1.2),
            fontsize=8.5, weight='bold', color='#1d6f65')

ax.set_title('Dynamic Evolution of Ionic Child-Langmuir Current Density (0 – 400 ns)\n' +
             r'($W^+$ Plasma Expansion: $d = 1.6315$ mm, $c_{\mathrm{exp}} = 4252$ m/s, $C_{\mathrm{filter}} = 100$ pF)',
             fontsize=11.0, weight='bold', pad=12)
ax.set_xlabel('Elapsed Time $t$ (ns)', fontsize=10.5)
ax.set_ylabel(r'Ionic Current Density $J_{CL,\mathrm{ionic}}(t)$ ($\mathrm{kA/m^2}$)', fontsize=10.5)
ax.set_xlim(-8, 405)
ax.set_ylim(-2, 72)
ax.grid(True, linestyle=':', alpha=0.55)
ax.legend(loc='upper left', fontsize=8.3, framealpha=0.96)

plt.tight_layout()
plt.show()