import pandas as pd 
import matplotlib.pyplot as plt 
import numpy as np
file_path = r'C:\Users\user\Downloads\Electrical Data\Electrical Data\MOSFET_ID_VDS.csv'
try:
 df= pd.read_csv(file_path)
 print("CSV file succesfully loaded!")
 print(df.columns)
except FileNotFoundError:
 print(f"Error: Could not find '{file_path}' . Check the path and try again.")
 exit()
plt.figure (1, figsize=(10,6))
for v_gs, group in df.groupby('V_GS (V)'):
 plt.plot(
    group['V_DS (V)'],
    group['I_D (mA)'],
    marker='o',
    linewidth=2,
    label=f'$V_{{GS}} $ = {v_gs} V'
 )
plt.title('MOSFET OUTPUT Characteristics ($I_D$ vs $V_{DS} $)',
   fontsize=14, fontweight='bold', pad=15)      
plt.xlabel('Drain-to-Source Voltage, $V_{DS}$ (V)', fontsize=12, labelpad=10)
plt.ylabel ('Drain Current, $I_D$ (mA)', fontsize=12, labelpad=10)
plt.legend(title='Gate-source Voltage', title_fontsize='11',loc='upper left', fontsize='10')
plt.grid(True,  linestyle='--', alpha=0.6)
plt.tight_layout ()
plt.savefig('id_vds.png', dpi=300)
plt.figure(2, figsize=(10, 6))
for v_gs, group in df.groupby('V_GS (V)'):
 v_ds = group['V_DS (V)']
 i_d = group['I_D (mA)']
 did_dvds = np.gradient(i_d, v_ds) # numerical derivative
 plt.plot(
 v_ds,
 did_dvds,
marker='s',
linestyle='--',
linewidth=2,
label=f'$V_{{GS}}$ = {v_gs} V'
)
plt.title('MOSFET Differential Output Conductance ($g_d = dI_D/dV_{DS}$)',
fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Drain-to-Source Voltage, $V_{DS}$ (V)', fontsize=12, labelpad=10)
plt.ylabel('Conductance, $g_d$ (mS or mA/V)', fontsize=12, labelpad=10)
plt.legend(title='Gate-Source Voltage', loc='upper right', fontsize='10')
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
# Display the figure
plt.show()