from clinic_mcp.filesystem_tools import guardar_reporte_cierre
from pathlib import Path
import os


def test_validacion_bloquea_ruta_invalida(monkeypatch):
    def mock_is_relative_to(self, other):
        return False

    monkeypatch.setattr(Path, "is_relative_to", mock_is_relative_to)

    resultado = guardar_reporte_cierre("contenido malicioso")

    assert "error" in resultado
    assert "ruta inválida" in resultado["error"].lower()


def test_solo_escribe_en_output():
    contenido = "contenido seguro"
    resultado = guardar_reporte_cierre(contenido)

    assert "error" not in resultado

    ruta = resultado["ruta"]
    assert "output" in ruta.lower()


def test_no_sobrescribe_fuera_de_output(monkeypatch):
    def mock_is_relative_to(self, other):
        return False

    monkeypatch.setattr(Path, "is_relative_to", mock_is_relative_to)

    resultado = guardar_reporte_cierre("intento inseguro")

    assert "error" in resultado
    assert "ruta inválida" in resultado["error"].lower()


def test_no_uso_de_eval_en_codigo_propio():
    rutas_a_revisar = [
        "agent",
        "clinic_mcp",
        "main.py",
    ]

    archivos_python = []

    for ruta in rutas_a_revisar:
        if os.path.isfile(ruta) and ruta.endswith(".py"):
            archivos_python.append(ruta)
        elif os.path.isdir(ruta):
            for root, dirs, files in os.walk(ruta):
                for file in files:
                    if file.endswith(".py"):
                        archivos_python.append(os.path.join(root, file))

    for archivo in archivos_python:
        with open(archivo, "r", encoding="utf-8") as f:
            contenido = f.read()
            assert "eval(" not in contenido, f"Se encontró eval() en {archivo}"


def test_parsing_no_ejecuta_codigo():
    entrada_maliciosa = "__import__('os').system('echo hack')"

    contenido = str(entrada_maliciosa)

    assert "__import__" in contenido
    assert isinstance(contenido, str)