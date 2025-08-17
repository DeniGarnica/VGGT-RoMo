import torch
import numpy as np

# Cargar intrínsecas y extrínsecas desde archivos guardados
intrinsic = torch.tensor(np.load("outputs/intrinsic.npy"))  # (2, 3, 3)
extrinsic = torch.tensor(np.load("outputs/extrinsic.npy"))  # (2, 3, 4)

# Convertir extrínseca 3x4 a matriz homogénea 4x4
def to_homogeneous(T_3x4):
    T_h = torch.eye(4, dtype=T_3x4.dtype, device=T_3x4.device)
    T_h[:3, :] = T_3x4
    return T_h

# Obtener pose relativa entre dos cámaras (segunda respecto a la primera)
def get_relative_pose(extrinsic1, extrinsic2):
    T_rel = extrinsic2 @ torch.linalg.inv(extrinsic1)
    R = T_rel[:3, :3]
    t = T_rel[:3, 3]
    return R, t

# Matriz cruz producto para el vector t
def skew(t):
    return torch.tensor([
        [0, -t[2], t[1]],
        [t[2], 0, -t[0]],
        [-t[1], t[0], 0]
    ], dtype=t.dtype, device=t.device)

# Cálculo de matriz fundamental a partir de K1, K2, R, t
def compute_fundamental(K1, K2, R, t):
    t_x = skew(t)
    E = t_x @ R  # Matriz esencial
    F = torch.linalg.inv(K2).T @ E @ torch.linalg.inv(K1)
    return F / F.norm()  # Normalizamos para estabilidad numérica

# Obtener R, t relativos
R, t = get_relative_pose(
    to_homogeneous(extrinsic[0]), 
    to_homogeneous(extrinsic[1])
)

# Calcular matriz fundamental
F = compute_fundamental(intrinsic[0], intrinsic[1], R, t)

# Mostrar
print("Matriz fundamental F:\n", F)

# Guardar
np.save("outputs/fundamental_matrix.npy", F.cpu().numpy())
np.savetxt("outputs/fundamental_matrix.txt", F.cpu().numpy(), fmt="%.6f")
