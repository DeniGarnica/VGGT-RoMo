import subprocess
import argparse

error = False
# --- Definir los pasos de la pipeline ---
pipeline = {
    1: ("Tracking con VGGT", ["python", "run_.py"]),
    2: ("Calcular matriz fundamental", ["python", "Deni_scripts/Fundamental_Mat.py"]),
    3: ("Calcular error de Sampson", ["python", "Deni_scripts/Epipolar_norm.py"]),
    4: ("Asociar puntos 2D ↔ 3D", ["python", "Deni_scripts/cloud_move.py"]),
    5: ("Pintar puntos 3D según error epipolar", ["python", "Deni_scripts/paint_points.py"]),
}

# --- Argumentos de línea de comandos ---
parser = argparse.ArgumentParser(description="Pipeline de reconstrucción 3D con errores epipolares.")
parser.add_argument("--skip", nargs="*", type=int, default=[],
                    help="Números de pasos a omitir (por ejemplo: --skip 1 4)")
args = parser.parse_args()

# --- Ejecutar pipeline ---
print("\n🚀 Iniciando pipeline...\n")
for step_num, (desc, command) in pipeline.items():
    if step_num in args.skip:
        print(f"⏩ Paso {step_num}: {desc} — OMITIDO")
        continue

    print(f"\n🔹 Paso {step_num}: {desc}")
    try:
        subprocess.run(command, check=True)
    except subprocess.CalledProcessError as e:
        error = True
        print(f"❌ Error en el paso {step_num}: {desc}")
        print(f"   Detalles: {e}")
        print("\n❌  El Pipeline no pudo finalizarse.")
        break

if not error:
    print("\n✅ Pipeline finalizada.")
