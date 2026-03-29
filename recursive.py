# recursive 2d tree 
# uses matplotlib
# pip install matplotlib numpy

import numpy as np
import matplotlib.pyplot as plt

def draw_branch(ax, x, y, angle, length, depth):
    # ax     = the drawing surface (matplotlib)
    # x, y   = where the branch starts
    # angle  = which direction it grows (in degrees)
    # length = how long this branch is
    # depth  = how many more levels of branching to do
    
    # Stop when we've gone deep enough
    if depth == 0:
        return
    
    # Calculate where this branch ends
    # We convert angle to radians because Python's math uses radians
    rad = np.radians(angle)
    x_end = x + length * np.sin(rad)
    y_end = y + length * np.cos(rad)
    
    # Draw the branch as a line
    # Thicker and greener near the base, thinner and browner at tips
    thickness = max(0.5, depth * 0.8)
    ax.plot([x, x_end], [y, y_end], 
            color='#4a7c59', linewidth=thickness)
    
    # Now grow TWO smaller branches from the tip
    # One turns left (+angle), one turns right (-angle)
    branch_angle = 25   # degrees — try changing this!
    shrink = 0.7        # each branch is 70% of its parent
    
    draw_branch(ax, x_end, y_end, 
                angle - branch_angle,  # left branch
                length * shrink, depth - 1)
    
    draw_branch(ax, x_end, y_end,
                angle + branch_angle,  # right branch
                length * shrink, depth - 1)

# Set up the drawing surface
fig, ax = plt.subplots(figsize=(8, 10))
ax.set_aspect('equal')
ax.axis('off')
ax.set_facecolor('#f8f8f0')

# Draw the tree! Start at bottom center, grow upward (angle=0)
draw_branch(ax, x=0, y=0, angle=0, length=80, depth=6)

plt.tight_layout()
plt.savefig('2dtree_.png', dpi=150, bbox_inches='tight')
plt.show()
print("Tree saved as my_tree.png!")