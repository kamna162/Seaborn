import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# Station coordinates (example)
stations = {
    "A": {"pos": (0, 0),   "radius": 30},
    "B": {"pos": (20, 0),  "radius": 50},
    "C": {"pos": (0, -50), "radius": 30}
}

sns.set(style="whitegrid")
fig, ax = plt.subplots(figsize=(8,8))

# Plot stations
for name, info in stations.items():
    x, y = info["pos"]
    ax.scatter(x, y, s=100, label=f"Station {name}")

    # Draw circle
    circle = plt.Circle((x, y), info["radius"], color='red', alpha=0.2)
    ax.add_patch(circle)

    # Label radius
    ax.text(x + info["radius"] * 0.6, y + 3,
            f"{info['radius']} km", color='black')

# Label each station
for name, info in stations.items():
    x, y = info["pos"]
    ax.text(x - 3, y + 3, name, fontsize=12, fontweight='bold')

# Map formatting
ax.set_title("City Map with Earthquake Radius and Distances", fontsize=14)
ax.set_xlabel("X Position (km)", fontsize=12)
ax.set_ylabel("Y Position (km)", fontsize=12)

# Equal aspect so circles stay circular
ax.set_aspect('equal', adjustable='box')

plt.legend()
plt.show()