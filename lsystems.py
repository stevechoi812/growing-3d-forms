# recreating bracketed l-systems from lindenmayer's book: the algorithmic beauty of plants pg. 25
import numpy as np
import matplotlib.pyplot as plt

# L-system string generator

# Looking at example a. 
# Iteration 0: F
# Iteration 1: F[+F]F[-F]F (replace every F with F[+F]F[-F]F)
# Iteration 2: F[+F]F[-F]F
            #  [+ F[+F]F[-F]F ]
            #  F[+F]F[-F]F
            #  [- F[+F]F[-F]F ]
            #  F[+F]F[-F]F

# Not growing one branch at a time, rewriting the entire structure simulateously.
# String just gets longer
def generate_lsystem(axiom, rules, iterations):
    """
    Expands the L-system string by applying production rules.
    
    axiom: starting string
    rules: dictionary of rewriting rules
    iterations: number of times to apply rules
    """
    current = axiom
    for _ in range(iterations):
        next_string = ""
        for char in current:
            next_string += rules.get(char, char)  # apply rule if exists
        current = next_string
    return current


# Turtle interpreter
def turtle_interpretation(commands, angle_deg=25.7, step=1.0):
    """
    Interprets the L-system string using turtle graphics logic.
    
    Returns list of line segments: [(x1,y1,x2,y2), ...]
    """
    angle = np.radians(angle_deg)

    # Current turtle state
    x, y = 0.0, 0.0
    direction = np.pi / 2  # start pointing UP

    stack = []  # for branches
    segments = []

    for cmd in commands:
        if cmd == 'F':
            # Move forward and draw a line
            new_x = x + step * np.cos(direction)
            new_y = y + step * np.sin(direction)

            segments.append((x, y, new_x, new_y))

            x, y = new_x, new_y

        elif cmd == 'X':
            # Ignore (used for node-rewriting)
            pass
        elif cmd == '+':
            direction += angle

        elif cmd == '-':
            direction -= angle

        elif cmd == '[':
            # Save current state
            stack.append((x, y, direction))

        elif cmd == ']':
            # Restore state
            x, y, direction = stack.pop()

    return segments

# Plotting
def plot_segments(segments):
    plt.figure(figsize=(6, 8))

    for (x1, y1, x2, y2) in segments:
        plt.plot([x1, x2], [y1, y2], color='green', linewidth=1)

    plt.axis('equal')
    plt.axis('off')
    plt.title("Bracketed L-System")
    plt.show()

# Run everything
if __name__ == "__main__":
    # Define system (from the text)
    axiom = "X"
    rules = {
        "X": "F[+X]F[-X]+X",
        "F": "FF"
    }

    iterations = 7

    # Generate string
    lsystem_string = generate_lsystem(axiom, rules, iterations)

    print("Generated string length:", len(lsystem_string))

    # Interpret and draw
    segments = turtle_interpretation(lsystem_string, angle_deg=20.0, step=1.0)

    plot_segments(segments)