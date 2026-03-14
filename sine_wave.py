import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

fig, ax = plt.subplots(figsize=(10, 6))
ax.set_xlim(0, 4*np.pi)
ax.set_ylim(-2, 2)
ax.set_title("Animated Sine Wave", fontsize=16, fontweight='bold')
ax.set_xlabel("x")
ax.set_ylabel("sin(x)")
ax.grid(True, alpha=0.3)

lines = []
colors = ['cyan', 'magenta', 'yellow', 'lime']
for i, color in enumerate(colors):
    l, = ax.plot([], [], lw=2, color=color, alpha=0.7)
    lines.append(l)

frames = 200
phase_shift = 2 * np.pi / frames

def init():
    for line in lines:
        line.set_data([], [])
    return lines

def update(frame):
    x = np.linspace(0, 4*np.pi, 1000)
    for i, line in enumerate(lines):
        offset = i * phase_shift
        phase = frame * phase_shift + offset
        y = np.sin(x + phase) * (1 + 0.3*np.sin(frame*0.05))
        line.set_data(x, y)
    return lines

ani = FuncAnimation(fig, update, frames=frames, init_func=init,
                    blit=True, interval=50, repeat=True)

print("Close the window to exit.")
plt.show()
