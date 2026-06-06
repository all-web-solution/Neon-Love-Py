import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.colors import LinearSegmentedColormap

num_t = 200  
num_v = 40   
t = np.linspace(0, 2 * np.pi, num_t)
v = np.linspace(0, np.pi, num_v)

T, V = np.meshgrid(t, v)

base_x = 16 * np.sin(T)**3
base_z = 13 * np.cos(T) - 5 * np.cos(2*T) - 2 * np.cos(3*T) - np.cos(4*T)

scale = np.sin(V)
thickness = 7 

x_target = (base_x * scale).flatten()
y_target = (np.cos(V) * thickness).flatten()
z_target = (base_z * scale).flatten()
num_particles = len(x_target) 

x_start = np.random.uniform(-2.0, 2.0, num_particles)
y_start = np.random.uniform(-2.0, 2.0, num_particles)
z_start = np.full(num_particles, -35.0)

x_current = np.copy(x_start)
y_current = np.copy(y_start)
z_current = np.copy(z_start)

speeds = np.random.uniform(0.12, 0.28, num_particles) 

warna_kustom = ['#1a0011', '#660033', '#cc0066', '#ff3399', '#ffb3d9', '#ffffff']
neon_cmap = LinearSegmentedColormap.from_list("neon_love", warna_kustom)

z_norm = (z_target - z_target.min()) / (z_target.max() - z_target.min())
y_norm = (y_target - y_target.min()) / (y_target.max() - y_target.min())

intensitas_cahaya = np.clip((0.6 * z_norm) + (0.4 * y_norm), 0, 1)
colors = neon_cmap(intensitas_cahaya)

sizes = 2 + 15 * np.abs(np.sin(V)).flatten()

fig = plt.figure(figsize=(10, 10), facecolor='#000000') 
ax = fig.add_subplot(111, projection='3d')
ax.set_facecolor('#000000')
ax.axis('off')
ax.set_box_aspect((1, 1, 1))

scatter = ax.scatter(x_current, y_current, z_current, 
                     c=colors, s=sizes, alpha=0.85, edgecolors='none')

ax.set_xlim(-20, 20)
ax.set_ylim(-15, 15)
ax.set_zlim(-35, 20)


def update(frame):
    global x_current, y_current, z_current
    
    x_current += (x_target - x_current) * speeds
    y_current += (y_target - y_current) * speeds
    z_current += (z_target - z_current) * speeds
    
    ax.view_init(elev=10, azim=frame * 1.5)
    
    scatter._offsets3d = (x_current, y_current, z_current)
    return scatter,

ani = animation.FuncAnimation(fig, update, frames=300, interval=20, blit=False)

plt.show()