import numpy as np
import open3d as o3d
import torch
import cv2
from tqdm import tqdm  # <-- nuevo

# --- Cargar datos ---
tracked = np.load("outputs/tracked_points.npy")  # shape (2, N, 2)
epinorms = np.load("outputs/points_with_epipolar_score.npy")  # shape (N,)
intrinsic = np.load("outputs/intrinsic.npy")
extrinsic = np.load("outputs/extrinsic.npy")

# Cargar nube
pcd = o3d.io.read_point_cloud("outputs/cloud_0.ply")
points = np.asarray(pcd.points)
colors = np.asarray(pcd.colors)

# --- Proyectar puntos 3D a imagen 1 ---
pts3d_h = np.hstack([points, np.ones((points.shape[0], 1))])  # (N, 4)
proj = intrinsic[0] @ extrinsic[0][:3, :]  # (3, 4)
pts2d = (proj @ pts3d_h.T).T  # (N, 3)
pts2d /= pts2d[:, 2:3]        # divide por z

# --- Buscar correspondencias ---
tracked_0 = tracked[0]  # (N, 2)
epinorms = epinorms[:,2]
umbral = np.percentile(epinorms, 0)

new_colors = colors.copy()
# print("pts2d.shape:", pts2d.shape)
# print("new_colors.shape:", new_colors.shape)

# # Progreso visual con tqdm
# for i, (pt2d, norm) in tqdm(enumerate(zip(tracked_0, epinorms)), total=len(tracked_0), desc="Coloreando puntos"):
#     if norm < umbral:
#         continue
#     dists = np.linalg.norm(pts2d[:, :2] - pt2d, axis=1)
#     idx_closest = np.argmin(dists)
#     new_colors[idx_closest] = [1.0, 1.0, 1.0]  # blanco

# # --- Guardar nueva nube ---
# pcd.colors = o3d.utility.Vector3dVector(new_colors)
# o3d.io.write_point_cloud("outputs/cloud_epipolar_high.ply", pcd)
