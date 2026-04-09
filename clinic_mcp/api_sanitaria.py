import requests

def obtener_alerta_sanitaria():
    url = "https://disease.sh/v3/covid-19/all"

    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        data = response.json()

        resultado = {
            "casos_totales": data.get("cases"),
            "muertes_totales": data.get("deaths"),
            "recuperados": data.get("recovered"),
            "activos": data.get("active"),
        }

        return resultado

    except requests.exceptions.Timeout:
        return {"error": "Timeout al consultar API externa"}

    except requests.exceptions.RequestException as e:
        return {"error": f"Error en la API externa: {str(e)}"}