from clinic_mcp.calculos_tools import calcular_ocupacion, proyectar_stock
from clinic_mcp.db_tools import obtener_resumen_turno
from clinic_mcp.filesystem_tools import guardar_reporte_cierre
from clinic_mcp.api_sanitaria import obtener_alerta_sanitaria
import requests


def test_calcular_ocupacion_capacidad_cero():
    resultado = calcular_ocupacion(10, 0)

    assert "error" in resultado
    assert "capacidad total debe ser mayor que cero" in resultado["error"].lower()


def test_proyectar_stock_cero_es_critico():
    resultado = proyectar_stock(0, 5)

    assert "error" not in resultado
    assert resultado["stock_proyectado_manana"] == 0
    assert resultado["clasificacion"] == "crítico"
    assert resultado["alerta_urgente"] is True


def test_obtener_resumen_turno_sin_datos(monkeypatch):
    # Simula DB sin datos
    def mock_fetchone():
        return None

    class MockCursor:
        def execute(self, *args, **kwargs):
            pass

        def fetchone(self):
            return None

    class MockConnection:
        def cursor(self):
            return MockCursor()

        def close(self):
            pass

    monkeypatch.setattr("clinic_mcp.db_tools.sqlite3.connect", lambda _: MockConnection())

    resultado = obtener_resumen_turno()

    assert "error" in resultado
    assert "no hay turnos" in resultado["error"].lower()


def test_guardar_reporte_error_escritura(monkeypatch):
    def mock_open(*args, **kwargs):
        raise Exception("Fallo de escritura")

    monkeypatch.setattr("builtins.open", mock_open)

    resultado = guardar_reporte_cierre("contenido de prueba")

    assert "error" in resultado
    assert "error al guardar archivo" in resultado["error"].lower()


def test_api_externa_timeout(monkeypatch):
    def mock_get(*args, **kwargs):
        raise requests.exceptions.Timeout()

    monkeypatch.setattr("requests.get", mock_get)

    resultado = obtener_alerta_sanitaria()

    assert "error" in resultado
    assert "timeout" in resultado["error"].lower()