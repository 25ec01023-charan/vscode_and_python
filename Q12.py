import numpy as np
import matplotlib.pyplot as plt


q = 1.602e-19           # Elementary charge (C)
eps_0 = 8.854e-12       # Permittivity of free space (F/m)
eps_ox = 3.9 * eps_0    # Permittivity of SiO2 (F/m)
eps_si = 11.7 * eps_0   # Permittivity of Silicon (F/m)
VT = 0.0259             # Thermal voltage at 300 K (V)
ni = 1.5e10 * 1e6       # Intrinsic carrier concentration (m^-3)

# Device Dimensions & Inputs for LONG CHANNEL
tox = 10e-9             # Oxide thickness (m)
NA = 1e16 * 1e6         # Substrate doping density (m^-3)
QF = 1e12 * 1e4         # Fixed oxide charge count per m^2
W = 4.0e-6              # Width (m)
L = 10.0e-6             # Long Channel Length (10 um)
Phi_m = 4.1             # Aluminum gate work function (eV)
mu_0 = 400 * 1e-4       # Low-field mobility (m^2/V*s)

# ==========================================
# 2. Calculated Parameters & Threshold Voltage
# ==========================================
Cox = eps_ox / tox                          
phi_F = VT * np.log(NA / ni)                
phi_s = 4.05 + 0.56 + phi_F                 
Phi_MS = Phi_m - phi_s                      
Qf = q * QF                                 

VFB = Phi_MS - (Qf / Cox)                  
gamma = np.sqrt(2 * q * eps_si * NA) / Cox  
Vth = VFB + 2 * phi_F + gamma * np.sqrt(2 * phi_F)  

beta = (mu_0 * Cox) * (W / L)              

# Voltage range setup
VGS_list = [1.0, 2.0, 3.0]
VDS = np.linspace(0, 4, 400)
def spice_level_1(VGS, VDS, Vth, beta):
    ID = np.zeros_like(VDS)
    Vov = VGS - Vth
    if Vov <= 0:
        return ID
    Vdsat = Vov
    for i, vds in enumerate(VDS):
        if vds < Vdsat:
            ID[i] = beta * (Vov * vds - 0.5 * vds**2)
        else:
            ID[i] = 0.5 * beta * (Vov**2)
    return ID
def spice_level_3(VGS, VDS, Vth, beta, mu_0, Cox, L, W):
    ID = np.zeros_like(VDS)
    Vov = VGS - Vth
    if Vov <= 0:
        return ID

    theta = 0.1   
    vmax = 1e5     
    
    mu_eff = mu_0 / (1.0 + theta * Vov)
    beta_eff = mu_eff * Cox * (W / L)
    
    E_sat = 2 * vmax / mu_eff
    Vdsat = (Vov * E_sat * L) / (Vov + E_sat * L)
    
    for i, vds in enumerate(VDS):
        if vds < Vdsat:
            ID[i] = beta_eff * (Vov * vds - 0.5 * vds**2) / (1.0 + vds / (E_sat * L))
        else:
            ID[i] = beta_eff * (Vov * Vdsat - 0.5 * Vdsat**2) / (1.0 + Vdsat / (E_sat * L))
            
    return ID

colors = ['red', 'blue', 'green']

for idx, VGS in enumerate(VGS_list):
    color = colors[idx]
    
    ID_L1 = spice_level_1(VGS, VDS, Vth, beta) * 1e3     
    ID_L3 = spice_level_3(VGS, VDS, Vth, beta, mu_0, Cox, L, W) * 1e3
    
    plt.plot(VDS, ID_L1, linestyle='-', linewidth=3.0, color=color, 
             label=f'Level 1 ($V_{{GS}} = {VGS:.0f}$ V)')
    
    # Level 3: Dotted Line immediately following in the same color
    plt.plot(VDS, ID_L3, linestyle=':', linewidth=3.0, color=color, 
             label=f'Level 3 ($V_{{GS}} = {VGS:.0f}$ V)')
    
plt.title('Long-Channel MOSFET ($L = 10\\ \\mu\\text{m}$): Level 1 vs. Level 3 Comparison', 
          fontsize=12, fontweight='bold')
plt.xlabel('Drain-to-Source Voltage, $V_{DS}$ (V)', fontsize=11)
plt.ylabel('Drain Current, $I_D$ (mA)', fontsize=11)
plt.grid(True, linestyle='--', alpha=0.7)
plt.legend(loc='upper left', fontsize=9, ncol=2)

plt.tight_layout()

# Save figure at 350 DPI
plt.savefig('long_channel_level1_vs_level3.png', dpi=350)
plt.show()