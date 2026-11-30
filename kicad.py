import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# Load 65 nm and discrete VTC data
df_65 = pd.read_table(
    r"C:\Users\user\OneDrive\Documents\cmos_65nm"
)
df_disc = pd.read_table(
    r"C:\Users\user\OneDrive\Documents\VDD_5"
)

print(df_65.columns)
print(df_disc.columns)

# Supply voltages
vdd_65 = 1.1
vdd_disc = 5.0

plt.figure(2, figsize=(10, 6))
plt.plot(
    df_65["v1"] / vdd_65,
    df_65['V(vout)/1.1'] / vdd_65,
    linewidth=1.5,
    label=f'65 nm CMOS ($V_{{DD}}$={vdd_65}V)',
)
plt.plot(
    df_disc['vin'] / vdd_disc,
    df_disc['V(vout)'] / vdd_disc,
    linewidth=1.5,
    label=f'Discrete CMOS ($V_{{DD}}$={vdd_disc}V)',
)

plt.title(
    'NORMALIZED VOLTAGE TRANSFER CHARACTERISTICS (65 nm vs DISCRETE)',
    fontsize=14,
    fontweight='bold',
    pad=15,
)
plt.xlabel('$V_{{in}} / V_{{DD}}$', fontsize=12, labelpad=10)
plt.ylabel('$V_{{out}} / V_{{DD}}$', fontsize=12, labelpad=10)
plt.xlim(0, 1)
plt.ylim(0, 1.05)
plt.grid(True, linestyle='--', alpha=0.6)
plt.legend(fontsize=11)
plt.tight_layout()
plt.savefig('vtc_overlay_L5.png', dpi=300)
plt.show()