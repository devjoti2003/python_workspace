import matplotlib.pyplot as plt

# Create figure
fig, axs = plt.subplots(1, 2, figsize=(8, 6))

# Common positions for glucose carbons (Fischer projection)
y_positions = [5, 4, 3, 2, 1, 0]  # C1 at top, C6 at bottom
labels = ["C1 (CHO)", "C2", "C3", "C4", "C5", "C6 (CH2OH)"]

# OH placements for D-glucose (Fischer)
d_oh_positions = {"C2": "right", "C3": "left", "C4": "right", "C5": "right"}
# OH placements for L-glucose (mirror image)
l_oh_positions = {"C2": "left", "C3": "right", "C4": "left", "C5": "left"}

def draw_glucose(ax, oh_positions, title):
    # Draw vertical carbon chain
    ax.plot([0, 0], [0, 5], color="black", linewidth=2)
    
    # Label each carbon and draw horizontal bonds
    for i, y in enumerate(y_positions):
        if i == 0:  # C1 aldehyde group
            ax.text(0, y, "CHO", ha="center", va="center", fontsize=10, fontweight="bold")
        elif i == 5:  # C6 CH2OH group
            ax.text(0, y, "CH₂OH", ha="center", va="center", fontsize=10, fontweight="bold")
        else:
            carbon = labels[i]
            c_num = f"C{6-i}" if i < 5 else "C6"
            ax.text(0, y, "C", ha="center", va="center", fontsize=10)
            
            # Draw OH and H positions
            if oh_positions[carbon] == "right":
                ax.text(0.6, y, "OH", ha="center", va="center", fontsize=10, color="blue")
                ax.text(-0.6, y, "H", ha="center", va="center", fontsize=10, color="red")
            else:
                ax.text(-0.6, y, "OH", ha="center", va="center", fontsize=10, color="blue")
                ax.text(0.6, y, "H", ha="center", va="center", fontsize=10, color="red")
    
    ax.set_title(title, fontsize=12, fontweight="bold")
    ax.axis("off")

# Draw D-Glucose (Fischer)
draw_glucose(axs[0], d_oh_positions, "D-Glucose (Fischer Projection)")

# Draw L-Glucose (Fischer)
draw_glucose(axs[1], l_oh_positions, "L-Glucose (Fischer Projection)")

plt.tight_layout()
plt.show()

    
