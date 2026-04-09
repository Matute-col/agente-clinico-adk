from clinic_mcp.calculos_tools import calcular_ocupacion, proyectar_stock
from clinic_mcp.db_tools import obtener_resumen_turno, obtener_stock_y_consumo
from clinic_mcp.filesystem_tools import guardar_reporte_cierre


def test_calcula_ocupacion_correctamente():
    resultado = calcular_ocupacion(5, 20)

    assert "error" not in resultado
    assert resultado["total_pacientes"] == 5
    assert resultado["capacidad_total"] == 20
    assert resultado["porcentaje_ocupacion"] == 25.0


def test_proyecta_stock_correctamente():
    resultado = proyectar_stock(25, 8)

    assert "error" not in resultado
    assert resultado["stock_disponible"] == 25
    assert resultado["consumido_hoy"] == 8
    assert resultado["stock_proyectado_manana"] == 17
    assert resultado["clasificacion"] == "normal"
    assert resultado["alerta_urgente"] is False


def test_obtener_resumen_turno_retorna_estructura_valida():
    resultado = obtener_resumen_turno()

    assert "error" not in resultado
    assert "turno_id" in resultado
    assert "fecha" in resultado
    assert "hora_inicio" in resultado
    assert "hora_cierre" in resultado
    assert "capacidad_total" in resultado
    assert "total_pacientes" in resultado
    assert "top_diagnosticos" in resultado
    assert isinstance(resultado["top_diagnosticos"], list)


def test_obtener_stock_y_consumo_retorna_estructura_valida():
    resultado = obtener_stock_y_consumo()

    assert "error" not in resultado
    assert "turno_id" in resultado
    assert "medicamentos" in resultado
    assert isinstance(resultado["medicamentos"], list)

    for medicamento in resultado["medicamentos"]:
        assert "medicamento" in medicamento
        assert "consumido" in medicamento
        assert "stock_disponible" in medicamento


def test_guardar_reporte_cierre_crea_archivo_correctamente():
    contenido = "# Reporte de prueba\n\nEste es un reporte de prueba."
    resultado = guardar_reporte_cierre(contenido)

    assert "error" not in resultado
    assert resultado["status"] == "ok"
    assert "ruta" in resultado
    assert resultado["ruta"].endswith(".md")
    assert resultado["mensaje"] == "Reporte guardado correctamente"