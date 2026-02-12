import matplotlib.pyplot as plt
import matplotlib.patches as patches

def create_hickory_venn_diagram():

    fig, ax = plt.subplots(figsize=(10, 10))
    
    fig.patch.set_facecolor('#E6E6E6')
    ax.set_facecolor('#E6E6E6')

    circle_settings = [
        {'center': (0.35, 0.6), 'radius': 0.35},  # Top Left
        {'center': (0.65, 0.6), 'radius': 0.35},  # Top Right
        {'center': (0.5, 0.35), 'radius': 0.35}   # Bottom
    ]

    for circle in circle_settings:
        c = patches.Circle(
            circle['center'], 
            circle['radius'], 
            linewidth=6, 
            edgecolor='black', 
            facecolor='none'
        )
        ax.add_patch(c)
    
    text_elements = [
        (0.20, 0.70, 'K', 'black', 35),
        (0.15, 0.60, 'E', 'black', 35),
        (0.25, 0.55, 'L', 'blue', 35), # Blue distractor
        (0.28, 0.75, 'Z', 'black', 35),

        (0.80, 0.70, 'S', 'black', 35),
        (0.85, 0.60, 'C', 'black', 35),
        (0.75, 0.55, 'O', 'black', 35),
        (0.72, 0.75, 'Q', 'black', 35),

        (0.50, 0.10, 'Ω', 'black', 40),
        (0.40, 0.15, 'Ψ', 'black', 40),
        (0.60, 0.15, 'ξ', 'black', 40),
        (0.50, 0.20, 'λ', 'green', 40), # Green distractor

        (0.50, 0.75, 'B', 'black', 35), # B has straight line + curves
        (0.50, 0.65, 'D', 'red', 35),   # D has straight line + curve (Red distractor)
        (0.50, 0.58, 'P', 'black', 35),

        (0.30, 0.40, 'Γ', 'black', 40), # Gamma (Straight lines)
        (0.35, 0.32, 'Δ', 'black', 40), # Delta (Straight lines)
        (0.25, 0.35, 'Σ', 'black', 40), # Sigma (Straight lines)

        # Intersection: Top Right & Bottom (Curved lines & Greek)
        (0.70, 0.40, 'θ', 'black', 40), # Theta (Curves)
        (0.65, 0.32, 'φ', 'black', 40), # Phi (Curves)
        (0.75, 0.35, 'G', 'black', 40), # Epsilon (Curves)

        (0.50, 0.45, 'T', 'black', 45)  # The question mark implies the puzzle
    ]

    for x, y, char, color, size in text_elements:
        ax.text(
            x, y, char, 
            color=color, 
            fontsize=size, 
            ha='center', 
            va='center', 
            fontfamily='serif', 
            fontweight='bold'
        )

    # 4. Final Formatting
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_aspect('equal')
    ax.axis('off') # Remove axes for clean image

    # 5. Save/Show
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    create_hickory_venn_diagram()
