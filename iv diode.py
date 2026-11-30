import pandas as pd 
import matplotlib.pyplot as plt 
import numpy as np 

file_path = r'C:\Users\user\Downloads\Electrical Data\Electrical Data\Diode_IV_Temperature.csv'

try:
    dft = pd.read_csv(file_path)
    print("CSV file successfully loaded!")
    print(dft.columns)
except FileNotFoundError:
    print(f"Error: Could not find '{file_path}'. Check the path and try again.")
    exit()

fig, ax = plt.subplots( figsize=(11, 8))

# Group data by V_DS
for temp, g in dft.groupby ('T (C)'):

    g = g.sort_values('V (V)')

    # Numerical derivative (mA/V = mS)
    gm = np.gradient(g['I (mA)'], g['T (C)'])

    # Transfer characteristics
    ax.plot(
        g['V (V)'],  g['I (mA)'], linewidth=2,
        label=f"T={temp}°C"
        )

# Left plot
ax.set_title( 'IV graph of Diode with temp change',
    fontweight='bold'

)
ax.set_xlabel('I (mA)')
ax.set_ylabel('V (V)')


# Formatting
ax.grid(True, linestyle='--', alpha=0.)
ax.legend(fontsize=9)

plt.tight_layout()
plt.savefig('IV.png', dpi=350)

plt.show()