import sqlite3
from pathlib import Path


DB_PATH = Path(__file__).parent / "clinica.db"


def create_tables() -> None:
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS turno (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        fecha TEXT NOT NULL,
        hora_inicio TEXT NOT NULL,
        hora_cierre TEXT NOT NULL,
        capacidad_total INTEGER NOT NULL
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS paciente (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        turno_id INTEGER NOT NULL,
        FOREIGN KEY (turno_id) REFERENCES turno(id)
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS diagnostico (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS paciente_diagnostico (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        paciente_id INTEGER NOT NULL,
        diagnostico_id INTEGER NOT NULL,
        FOREIGN KEY (paciente_id) REFERENCES paciente(id),
        FOREIGN KEY (diagnostico_id) REFERENCES diagnostico(id)
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS medicamento (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS consumo (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        turno_id INTEGER NOT NULL,
        medicamento_id INTEGER NOT NULL,
        cantidad_consumida INTEGER NOT NULL,
        FOREIGN KEY (turno_id) REFERENCES turno(id),
        FOREIGN KEY (medicamento_id) REFERENCES medicamento(id)
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS stock (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        medicamento_id INTEGER NOT NULL,
        cantidad_disponible INTEGER NOT NULL,
        FOREIGN KEY (medicamento_id) REFERENCES medicamento(id)
    )
    """)

    conn.commit()
    conn.close()


def seed_data() -> None:
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("DELETE FROM paciente_diagnostico")
    cursor.execute("DELETE FROM paciente")
    cursor.execute("DELETE FROM diagnostico")
    cursor.execute("DELETE FROM consumo")
    cursor.execute("DELETE FROM stock")
    cursor.execute("DELETE FROM medicamento")
    cursor.execute("DELETE FROM turno")

    cursor.execute("""
    INSERT INTO turno (fecha, hora_inicio, hora_cierre, capacidad_total)
    VALUES (?, ?, ?, ?)
    """, ("2026-04-08", "07:00", "15:00", 20))

    turno_id = cursor.lastrowid

    pacientes = [
        ("Ana Gómez", turno_id),
        ("Luis Pérez", turno_id),
        ("María Torres", turno_id),
        ("Carlos Ruiz", turno_id),
        ("Sofía Herrera", turno_id),
    ]
    cursor.executemany("""
    INSERT INTO paciente (nombre, turno_id)
    VALUES (?, ?)
    """, pacientes)

    diagnosticos = [
        ("Gripe",),
        ("Migraña",),
        ("Gastroenteritis",),
    ]
    cursor.executemany("""
    INSERT INTO diagnostico (nombre)
    VALUES (?)
    """, diagnosticos)

    cursor.execute("SELECT id FROM paciente ORDER BY id")
    paciente_ids = [row[0] for row in cursor.fetchall()]

    cursor.execute("SELECT id, nombre FROM diagnostico")
    diagnostico_map = {nombre: diag_id for diag_id, nombre in cursor.fetchall()}

    relaciones = [
        (paciente_ids[0], diagnostico_map["Gripe"]),
        (paciente_ids[1], diagnostico_map["Migraña"]),
        (paciente_ids[2], diagnostico_map["Gripe"]),
        (paciente_ids[3], diagnostico_map["Gastroenteritis"]),
        (paciente_ids[4], diagnostico_map["Gripe"]),
    ]
    cursor.executemany("""
    INSERT INTO paciente_diagnostico (paciente_id, diagnostico_id)
    VALUES (?, ?)
    """, relaciones)

    medicamentos = [
        ("Acetaminofén",),
        ("Ibuprofeno",),
        ("Suero oral",),
    ]
    cursor.executemany("""
    INSERT INTO medicamento (nombre)
    VALUES (?)
    """, medicamentos)

    cursor.execute("SELECT id, nombre FROM medicamento")
    medicamento_map = {nombre: med_id for med_id, nombre in cursor.fetchall()}

    consumos = [
        (turno_id, medicamento_map["Acetaminofén"], 8),
        (turno_id, medicamento_map["Ibuprofeno"], 4),
        (turno_id, medicamento_map["Suero oral"], 2),
    ]
    cursor.executemany("""
    INSERT INTO consumo (turno_id, medicamento_id, cantidad_consumida)
    VALUES (?, ?, ?)
    """, consumos)

    stock = [
        (medicamento_map["Acetaminofén"], 25),
        (medicamento_map["Ibuprofeno"], 10),
        (medicamento_map["Suero oral"], 5),
    ]
    cursor.executemany("""
    INSERT INTO stock (medicamento_id, cantidad_disponible)
    VALUES (?, ?)
    """, stock)

    conn.commit()
    conn.close()


if __name__ == "__main__":
    create_tables()
    seed_data()
    print("Base de datos creada y poblada correctamente.")