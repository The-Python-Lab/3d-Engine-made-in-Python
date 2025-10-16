# This file handles the camera projection for our 3D engine.
import numpy as np

class Camera:
    def __init__(self, position=np.array([0.0, 0.0, -5.0]), fov=90, near=0.1, far=1000):
        self.position = position
        self.fov = np.deg2rad(fov)
        self.near = near
        self.far = far
        self.yaw = 0.0
        self.pitch = 0.0

    def get_forward_vector(self):
        """Return the camera's forward direction based on yaw and pitch."""
        fx = np.cos(self.pitch) * np.sin(self.yaw)
        fy = np.sin(self.pitch)
        fz = np.cos(self.pitch) * np.cos(self.yaw)
        forward = np.array([fx, fy, fz], dtype=float)
        return forward / np.linalg.norm(forward)

    def get_right_vector(self):
        """Return the camera's right direction based on yaw."""
        up = np.array([0, 1, 0], dtype=float)
        forward = self.get_forward_vector()
        right = np.cross(forward, up)
        return right / np.linalg.norm(right)

    def move(self, direction):
        """Move the camera position by a given direction vector."""
        self.position += direction

    def rotate(self, yaw_delta, pitch_delta):
        """Rotate the camera with given yaw and pitch changes."""
        self.yaw += yaw_delta
        self.pitch += pitch_delta

        self.pitch = np.clip(self.pitch, -np.pi / 2 + 0.01, np.pi / 2 - 0.01)
        self.yaw %= 2 * np.pi

    def project(self, vertices, screen_width, screen_height):
        """Convert 3D coordinates to 2D screen positions using perspective projection."""
        projected_vertices = []
        f = 1 / np.tan(self.fov / 2)

        rotation_y = np.array([
            [np.cos(self.yaw), 0, np.sin(self.yaw)],
            [0, 1, 0],
            [-np.sin(self.yaw), 0, np.cos(self.yaw)]
        ])
        right = self.get_right_vector()
        ux, uy, uz = right
        cos_p = np.cos(self.pitch)
        sin_p = np.sin(self.pitch)
        rotation_x = np.array([
            [cos_p + ux**2 * (1- cos_p), ux*uy*(1- cos_p) - uz*sin_p, ux*uz*(1- cos_p) + uy*sin_p],
            [uy*ux*(1 - cos_p) + uz*sin_p, cos_p + uy**2 * (1 - cos_p),  uy*uz*(1 - cos_p) - ux*sin_p],
            [uz*ux*(1 - cos_p) - uy*sin_p, uz*uy*(1 - cos_p) + ux*sin_p, cos_p + uz**2 * (1 - cos_p)]
        ])
        rotation_matrix = rotation_x @ rotation_y

        for vertex in vertices:
            transformed = np.dot(vertex - self.position, rotation_matrix)
            x, y, z = transformed
            if z <= self.near:
                projected_vertices.append(None)
                continue

            px = (x * f) / z * (screen_width / 2) + (screen_width / 2)
            py = (-y * f) / z * (screen_height / 2) + (screen_height / 2)
            projected_vertices.append([px, py, z])
        return np.array(projected_vertices, dtype=object)















