# This file handles transformations like rotation and movement.
import numpy as np

def rotate_x(vertices, angles):
    """Rotate vertices around the X-axis."""
    rotation_matrix = np.array([
        [1, 0, 0],
        [0, np.cos(angles), -np.sin(angles)],
        [0, np.sin(angles), np.cos(angles)]
    ])
    return np.dot(vertices, rotation_matrix)

def rotate_y(vertices, angles):
    """Rotate all vertices around the Y-axis by the given angle."""
    rotation_matrix = np.array([
        [np.cos(angles), 0, np.sin(angles)],
        [0, 1, 0],
        [-np.sin(angles), 0, np.cos(angles)]
    ])
    return np.dot(vertices, rotation_matrix)

def rotate_z(vertices, angles):
    """Rotate vertices around the Z-axis."""
    rotation_matrix = np.array([
    [np.cos(angles), -np.sin(angles), 0],
    [np.sin(angles), np.cos(angles), 0],
    [0, 0, 1]
    ])
    return np.dot(vertices, rotation_matrix)
















