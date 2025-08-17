import numpy as np

# --- Cargar datos ---
tracked_points = np.load("outputs/tracked_points.npy")  # (2, N, 2)
F = np.load("outputs/fundamental_matrix.npy")  # (3, 3)

# --- Separar puntos ---
pts1 = tracked_points[0]  # (N, 2)
pts2 = tracked_points[1]  # (N, 2)

# --- Convertir a homogéneas ---
pts1_h = np.concatenate([pts1, np.ones((pts1.shape[0], 1))], axis=1)  # (N, 3)
pts2_h = np.concatenate([pts2, np.ones((pts2.shape[0], 1))], axis=1)  # (N, 3)

# --- Calcular error de Sampson ---
Fx1 = F @ pts1_h.T  # (3, N)
Ftx2 = F.T @ pts2_h.T  # (3, N)

numerators = np.sum(pts2_h * (F @ pts1_h.T).T, axis=1) ** 2  # (N,)
denominators = Fx1[0]**2 + Fx1[1]**2 + Ftx2[0]**2 + Ftx2[1]**2 + 1e-8  # (N,)
sampson_errors = numerators / denominators  # (N,)
sampson_errors = sampson_errors[:, None]

# --- Guardar resultados ---
output = np.concatenate([pts1, sampson_errors], axis=1)  # (N, 3)
np.save("outputs/points_with_epipolar_score.npy", output)
print("Errores de Sampson guardados en: outputs/points_with_epipolar_score.npy")
