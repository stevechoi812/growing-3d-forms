# Run: pip install trimesh numpy scipy

import numpy as np
import trimesh
from trimesh.transformations import rotation_matrix


def make_cylinder_between(p1, p2, radius):
    p1, p2 = np.array(p1, dtype=float), np.array(p2, dtype=float)

    vec = p2 - p1
    length = np.linalg.norm(vec)

    if length < 1e-3:
        return None

    # Create cylinder along Z axis
    cyl = trimesh.creation.cylinder(radius=radius, height=length, sections=8)

    # Direction of branch
    direction = vec / length
    z_axis = np.array([0, 0, 1])

    # Rotation axis
    axis = np.cross(z_axis, direction)
    if np.linalg.norm(axis) > 1e-6:
        axis = axis / np.linalg.norm(axis)
        angle = np.arccos(np.clip(np.dot(z_axis, direction), -1, 1))
        rot = rotation_matrix(angle, axis)
        cyl.apply_transform(rot)

    # Move to midpoint
    midpoint = (p1 + p2) / 2
    cyl.apply_translation(midpoint)

    return cyl


def random_branch_direction(direction, spread_rad):
    direction = direction / np.linalg.norm(direction)

    # Create random perpendicular axis
    rand_vec = np.random.randn(3)
    rand_vec /= np.linalg.norm(rand_vec)

    axis = np.cross(direction, rand_vec)
    if np.linalg.norm(axis) < 1e-6:
        axis = np.array([1, 0, 0])
    axis /= np.linalg.norm(axis)

    # Tilt away from parent
    rot1 = rotation_matrix(spread_rad, axis)
    new_dir = rot1[:3, :3].dot(direction)

    # Rotate around parent for variation
    angle = np.random.uniform(0, 2 * np.pi)
    rot2 = rotation_matrix(angle, direction)
    new_dir = rot2[:3, :3].dot(new_dir)

    return new_dir / np.linalg.norm(new_dir)


def grow_3d_tree(pos, direction, length, radius, depth, meshes,
                 spread=30, shrink=0.7, min_radius=0.5):

    if depth == 0 or radius < min_radius:
        return

    pos = np.array(pos)
    direction = direction / np.linalg.norm(direction)

    # Compute next point
    tip = pos + direction * length

    # Add cylinder
    cyl = make_cylinder_between(pos, tip, radius)
    if cyl is not None:
        meshes.append(cyl)

    # Add sphere at joint (smooth connection)
    joint = trimesh.creation.icosphere(radius=radius)
    joint.apply_translation(tip)
    meshes.append(joint)

    # Number of children
    num_children = 2

    for _ in range(num_children):
        new_dir = random_branch_direction(direction, np.radians(spread))

        # Stronger shrinking (fix thickness issue)
        child_radius = radius * shrink

        grow_3d_tree(
            tip,
            new_dir,
            length * shrink,
            child_radius,
            depth - 1,
            meshes,
            spread,
            shrink,
            min_radius
        )


# === MAIN ===
meshes = []

grow_3d_tree(
    pos=[0, 0, 0],
    direction=[0, 0, 1],
    length=40,
    radius=4,
    depth=6,
    meshes=meshes,
    spread=25,
    shrink=0.65,
    min_radius=0.6
)

print(f"Generated {len(meshes)} mesh parts")

# Combine everything
combined = trimesh.util.concatenate(meshes)

# Add base for stability
base = trimesh.creation.cylinder(radius=10, height=3)
base.apply_translation([0, 0, -1.5])

final = trimesh.util.concatenate([combined, base])

# Export
final.export('fixed_tree_3d.stl')
print("Saved as fixed_tree_3d.stl")