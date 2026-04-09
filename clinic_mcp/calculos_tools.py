def calcular_ocupacion(total_pacientes: int, capacidad_total: int):
    try:
        if capacidad_total <= 0:
            return {"error": "La capacidad total debe ser mayor que cero"}

        porcentaje = (total_pacientes / capacidad_total) * 100

        return {
            "total_pacientes": total_pacientes,
            "capacidad_total": capacidad_total,
            "porcentaje_ocupacion": round(porcentaje, 2)
        }

    except Exception as e:
        return {"error": f"Error al calcular ocupación: {str(e)}"}


def proyectar_stock(stock_disponible: int, consumido_hoy: int):
    try:
        stock_proyectado = stock_disponible - consumido_hoy

        if stock_proyectado < 0:
            stock_proyectado = 0

        if stock_proyectado >= 10:
            clasificacion = "normal"
            alerta_urgente = False
        elif stock_proyectado >= 1:
            clasificacion = "bajo"
            alerta_urgente = False
        else:
            clasificacion = "crítico"
            alerta_urgente = True

        return {
            "stock_disponible": stock_disponible,
            "consumido_hoy": consumido_hoy,
            "stock_proyectado_manana": stock_proyectado,
            "clasificacion": clasificacion,
            "alerta_urgente": alerta_urgente
        }

    except Exception as e:
        return {"error": f"Error al proyectar stock: {str(e)}"}