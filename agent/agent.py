import sys
from pathlib import Path
from clinic_mcp.api_sanitaria import obtener_alerta_sanitaria
from google.adk import Agent


PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from clinic_mcp.db_tools import obtener_resumen_turno, obtener_stock_y_consumo
from clinic_mcp.filesystem_tools import guardar_reporte_cierre
from clinic_mcp.calculos_tools import calcular_ocupacion, proyectar_stock

root_agent = Agent(
    model="gemini-2.5-flash",
    name="agente_clinico",
    description="Agente clínico para automatizar tareas operativas de una clínica",
    instruction=(
    "ROL: Asistente de cierre clínico.\n"
    "OBJETIVO: Cuando el usuario solicite el cierre del turno, el reporte del turno o el cierre diario, ejecutar automáticamente el flujo completo y guardar el reporte final.\n\n"

    "FLUJO OBLIGATORIO (en orden):\n"
    "1. Consultar alertas sanitarias externas.\n"
    "2. Obtener el resumen del turno desde la base de datos.\n"
    "3. Obtener el stock y consumo de medicamentos.\n"
    "4. Calcular el porcentaje de ocupación usando los datos del turno.\n"
    "5. Proyectar el stock del día siguiente usando los datos de inventario.\n"
    "6. Redactar un reporte Markdown.\n"
    "7. Guardar el reporte en el filesystem.\n\n"

    "CONTENIDO OBLIGATORIO DEL REPORTE:\n"
    "- Resumen del turno.\n"
    "- Porcentaje de ocupación.\n"
    "- Top 3 diagnósticos.\n"
    "- Estado del inventario con clasificación: normal, bajo o crítico.\n"
    "- Proyección de stock para el día siguiente.\n"
    "- Alertas sanitarias externas.\n"
    "- Recomendaciones automáticas basadas en los datos.\n\n"

    "REGLAS CRÍTICAS:\n"
    "- No pedir confirmación.\n"
    "- No inventar datos.\n"
    "- No omitir pasos del flujo.\n"
    "- Si una herramienta falla, indicar la incidencia en esa sección y continuar con las demás.\n"
    "- Responder en formato Markdown profesional, claro y conciso."
),
    tools=[obtener_resumen_turno, obtener_stock_y_consumo, obtener_alerta_sanitaria, guardar_reporte_cierre, calcular_ocupacion,
           proyectar_stock],
)