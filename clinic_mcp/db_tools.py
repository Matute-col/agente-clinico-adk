import sqlite3
from pathlib import Path


DB_PATH = Path(__file__).resolve().parent.parent / "database" / "clinica.db"


def obtener_resumen_turno() -> dict:
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, fecha, hora_inicio, hora_cierre, capacidad_total
        FROM turno
        ORDER BY id DESC
        LIMIT 1
    """)
    turno = cursor.fetchone()

    if not turno:
        conn.close()
        return {"error": "No hay turnos registrados."}

    turno_id, fecha, hora_inicio, hora_cierre, capacidad_total = turno

    cursor.execute("""
        SELECT COUNT(*)
        FROM paciente
        WHERE turno_id = ?
    """, (turno_id,))
    total_pacientes = cursor.fetchone()[0]

    cursor.execute("""
        SELECT d.nombre, COUNT(*) as total
        FROM paciente_diagnostico pd
        JOIN diagnostico d ON pd.diagnostico_id = d.id
        JOIN paciente p ON pd.paciente_id = p.id
        WHERE p.turno_id = ?
        GROUP BY d.nombre
        ORDER BY total DESC
        LIMIT 3
    """, (turno_id,))
    top_diagnosticos = cursor.fetchall()

    conn.close()

    return {
        "turno_id": turno_id,
        "fecha": fecha,
        "hora_inicio": hora_inicio,
        "hora_cierre": hora_cierre,
        "capacidad_total": capacidad_total,
        "total_pacientes": total_pacientes,
        "top_diagnosticos": [
            {"diagnostico": nombre, "total": total}
            for nombre, total in top_diagnosticos
        ],
    }


def obtener_stock_y_consumo() -> dict:
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id
        FROM turno
        ORDER BY id DESC
        LIMIT 1
    """)
    turno = cursor.fetchone()

    if not turno:
        conn.close()
        return {"error": "No hay turnos registrados."}

    turno_id = turno[0]

    cursor.execute("""
        SELECT 
            m.nombre,
            c.cantidad_consumida,
            s.cantidad_disponible
        FROM consumo c
        JOIN medicamento m ON c.medicamento_id = m.id
        JOIN stock s ON s.medicamento_id = m.id
        WHERE c.turno_id = ?
        ORDER BY m.nombre ASC
    """, (turno_id,))
    resultados = cursor.fetchall()

    conn.close()

    return {
        "turno_id": turno_id,
        "medicamentos": [
            {
                "medicamento": nombre,
                "consumido": cantidad_consumida,
                "stock_disponible": cantidad_disponible,
            }
            for nombre, cantidad_consumida, cantidad_disponible in resultados
        ],
    }


if __name__ == "__main__":
    print("Resumen del turno:")
    print(obtener_resumen_turno())
    print()
    print("Stock y consumo:")
    print(obtener_stock_y_consumo())