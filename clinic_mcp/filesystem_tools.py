from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = BASE_DIR / "output"


def guardar_reporte_cierre(contenido: str):
    try:
        # Asegurar que la carpeta exista
        OUTPUT_DIR.mkdir(exist_ok=True)

        # Generar nombre de archivo seguro
        fecha = datetime.now().strftime("%Y-%m-%d")
        filename = f"cierre_{fecha}.md"

        file_path = OUTPUT_DIR / filename

        # Validación de seguridad (evita traversal)
        if not file_path.resolve().is_relative_to(OUTPUT_DIR.resolve()):
            return {"error": "Ruta inválida detectada"}

        # Escritura del archivo
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(contenido)

        return {
            "status": "ok",
            "ruta": str(file_path),
            "mensaje": "Reporte guardado correctamente"
        }

    except Exception as e:
        return {
            "error": f"Error al guardar archivo: {str(e)}"
        }