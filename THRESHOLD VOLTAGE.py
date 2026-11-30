import pandas as pd 
import matplotlib.pyplot as plt 
import numpy as np 

file_path = r'C:\Users\user\Downloads\Electrical Data\Electrical Data\MOSFET_ID_VGS.csv'

try:
    dft = pd.read_csv(file_path)
    print("CSV file successfully loaded!")
    print(dft.columns)
except FileNotFoundError:
    print(f"Error: Could not find '{file_path}'. Check the path and try again.")
    exit()

fig, ax = plt.subplots(1, 2, figsize=(11, 4.2))

# Group data by V_DS
for v_ds, g in dft.groupby('V_DS (V)'):

    # Sort by V_GS before taking derivative
    g = g.sort_values('V_GS (V)')

    # Numerical derivative (mA/V = mS)
    gm = np.gradient(g['I_D (mA)'], g['V_GS (V)'])

    # Transfer characteristics
    ax[0].plot(
        g['V_GS (V)'],  g['I_D (mA)'], linewidth=2,
          label=f'$V_{{DS}}$ = {v_ds} V'
    )

    # Transconductance
    ax[1].plot(
        g['V_GS (V)'],  gm, linewidth=2,
        label=f'$V_{{DS}}$ = {v_ds} V'
    )
ax[1].set_title( 'Transconductance $g_m = dI_D/dV_{GS}$',fontweight='bold'
)
ax[1].set_xlabel('$V_{GS}$ (V)')
ax[1].set_ylabel('$g_m$ (mS)')

# Formatting
for a in ax: a.grid(True, linestyle='--', alpha=0.6)
a.legend(fontsize=9)

plt.tight_layout()
plt.savefig('gm_transfer.png', dpi=300)
g = dft[dft['V_DS (V)'] == 5.0]

g = g.sort_values('V_GS (V)')

vgs = g['V_GS (V)'].to_numpy()
id_ = g['I_D (mA)'].to_numpy()



mask = (vgs >= 2) & (vgs <= 3)

x = vgs[mask]
y = id_[mask]

m, c = np.polyfit(x, y, 1)

vth = -c / m

print(f"Threshold Voltage = {vth:.3f} V")

plt.figure(figsize=(7,6))

plt.plot(vgs, id_, 'bo-', label=r'${I_D}$')
plt.plot(x, m*x+c, 'r', linewidth=2, label='Linear Fit')

xfit = np.linspace(vth, max(vgs), 100)
plt.plot(xfit, m*xfit+c, 'r--')

plt.axvline(vth, color='green', linestyle='--',
            label=f'$V_{{TH}}$ = {vth:.2f} V')

plt.scatter(vth, 0, color='black', s=50)

plt.xlabel('$V_{GS}$ (V)')
plt.ylabel(r'${I_D}$')
plt.title('Threshold Voltage by Linear Extrapolation')

plt.grid(True)
plt.legend()

plt.tight_layout()
plt.savefig('vth_extraction.png', dpi=300)

plt.show()