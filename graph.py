import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import linregress

# 1. Raw Data from Table 2
current_A = np.array([0.0256, 0.0300, 0.0370, 0.0390, 0.0640, 0.0670, 0.0880, 0.1200, 0.1700, 0.2940, 0.4690, 0.4950])
voltage_V = np.array([0.0120, 0.0130, 0.0160, 0.0170, 0.0290, 0.0290, 0.0350, 0.0530, 0.0740, 0.1170, 0.1900, 0.2100])

# 2. Calculate the Line of Best Fit
slope, intercept, r_value, p_value, std_err = linregress(current_A, voltage_V)
r_squared = r_value**2

# 3. Set up the Plot
plt.figure(figsize=(8, 6))
plt.scatter(current_A, voltage_V, color='#1f77b4', s=50, label='Measured Data', zorder=5)

# Plot the regression line spanning the full range of the graph
line_x = np.linspace(0, 0.55, 100)
line_y = slope * line_x + intercept
plt.plot(line_x, line_y, color='#d62728', linestyle='--', linewidth=2, label='Linear Fit', zorder=4)

# 4. Add Titles and Labels (Including Units as per rubric)
plt.title('Induced Secondary RMS Voltage vs. Primary RMS Current', fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Primary RMS Current, $I_{iRMS}$ (A)', fontsize=12, fontweight='bold')
plt.ylabel('Secondary RMS Voltage, $\epsilon_{oRMS}$ (V)', fontsize=12, fontweight='bold')

# 5. Add Equation and R^2 Text Box
eq_text = f"Linear Fit:\ny = {slope:.4f}x + {intercept:.4f}\n$R^2$ = {r_squared:.4f}"
plt.text(0.05, 0.20, eq_text, fontsize=12, 
         bbox=dict(facecolor='white', edgecolor='black', alpha=0.9, boxstyle='round,pad=0.5'))

# 6. Format Axes and Grid
plt.xlim(0, 0.55)
plt.ylim(0, 0.25)
plt.grid(True, linestyle='-', alpha=0.4)
plt.legend(loc='lower right', fontsize=11)

# 7. Save and Show the Graph
plt.tight_layout()
plt.savefig('induction_graph.png', dpi=300) # Saves a high-res image to your folder
plt.show()