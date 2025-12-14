import numpy as np
import matplotlib.pyplot as plt

# Create figure with 3 subplots
fig, axes = plt.subplots(1, 3, figsize=(15, 5))
fig.suptitle('Abstract 2D Line Plots - Material Science Data Visualization', fontsize=16, fontweight='bold')

# Plot 1: Spiral Wave Pattern
ax1 = axes[0]
t = np.linspace(0, 4 * np.pi, 1000)
x1 = t * np.cos(t)
y1 = t * np.sin(t)
ax1.plot(x1, y1, color='#FF6B6B', linewidth=2, alpha=0.8)
ax1.set_title('Spiral Wave Pattern', fontweight='bold')
ax1.set_xlabel('X-axis')
ax1.set_ylabel('Y-axis')
ax1.grid(True, alpha=0.3)
ax1.set_aspect('equal')

# Plot 2: Harmonic Oscillation
ax2 = axes[1]
x2 = np.linspace(0, 10, 500)
y2_1 = np.sin(2 * x2) * np.exp(-0.1 * x2)
y2_2 = np.cos(3 * x2) * np.exp(-0.15 * x2)
y2_3 = np.sin(5 * x2) * np.exp(-0.2 * x2)
ax2.plot(x2, y2_1, color='#4ECDC4', linewidth=2, label='Wave 1', alpha=0.8)
ax2.plot(x2, y2_2, color='#95E1D3', linewidth=2, label='Wave 2', alpha=0.8)
ax2.plot(x2, y2_3, color='#F38181', linewidth=2, label='Wave 3', alpha=0.8)
ax2.set_title('Harmonic Oscillation Decay', fontweight='bold')
ax2.set_xlabel('Time (s)')
ax2.set_ylabel('Amplitude')
ax2.legend()
ax2.grid(True, alpha=0.3)

# Plot 3: Lissajous Curve
ax3 = axes[2]
t3 = np.linspace(0, 2 * np.pi, 2000)
A, B = 3, 2
delta = np.pi / 2
x3 = A * np.sin(3 * t3 + delta)
y3 = B * np.sin(2 * t3)
ax3.plot(x3, y3, color='#AA96DA', linewidth=2, alpha=0.9)
ax3.set_title('Lissajous Curve (3:2 ratio)', fontweight='bold')
ax3.set_xlabel('X-axis')
ax3.set_ylabel('Y-axis')
ax3.grid(True, alpha=0.3)
ax3.set_aspect('equal')

# Adjust layout and save
plt.tight_layout()
plt.savefig('part3_plots.png', dpi=300, bbox_inches='tight')
print("✓ Successfully created 3 abstract 2D line plots!")
print("✓ Plots saved as 'part3_plots.png'")
plt.show()
