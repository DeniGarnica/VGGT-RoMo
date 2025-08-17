import numpy as np
import open3d as o3d

# --- Parámetros ---
cloud_path = "outputs/cloud_0.ply"
scores_path = "outputs/points_with_epipolar_score.npy"
output_path = "outputs/cloud_0_marked_colors.ply"

# --- Cargar nube de puntos ---
pcd = o3d.io.read_point_cloud(cloud_path)
points = np.asarray(pcd.points)
colors = np.asarray(pcd.colors)

# --- Cargar distancias epipolares ---
data = np.load(scores_path)  # (N, 3): x, y, error
epipolar_errors = data[:, 2]

# --- Calcular percentiles ---
p50 = np.percentile(epipolar_errors, 50)
p60 = np.percentile(epipolar_errors, 60)
p80 = np.percentile(epipolar_errors, 80)

# --- Colores por intervalo ---
color_amarillo = np.array([1.0, 1.0, 0.0])
color_naranja  = np.array([1.0, 0.5, 0.0])
color_rojo     = np.array([1.0, 0.0, 0.0])

# --- Pintar por rangos ---
for i, err in enumerate(epipolar_errors):
    if p50 <= err < p60:
        colors[i] = color_amarillo
    elif p60 <= err < p80:
        colors[i] = color_naranja
    elif err >= p80:
        colors[i] = color_rojo
    # Si está por debajo de p50, se deja su color original

# --- Guardar nube modificada ---
pcd.colors = o3d.utility.Vector3dVector(colors)
o3d.io.write_point_cloud(output_path, pcd, write_ascii=True)
print(f"Nube con puntos marcados guardada en: {output_path}")
