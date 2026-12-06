import requests
from historial_clima import AlmacenClima, RegistroClima


def ejecutar_pipeline_clima():
    url = "https://api.open-meteo.com/v1/forecast"
    parametros = {
        "latitude": 19.4326,
        "longitude": -99.1332,
        "current_weather": True,
    }

    try:
        # 1. Extract (Extraer desde la API)
        respuesta = requests.get(url, params=parametros, timeout=10)
        respuesta.raise_for_status()
        datos = respuesta.json()

        # 2. Transform (Transformar a nuestro objeto de dominio)
        clima = datos["current_weather"]
        registro = RegistroClima(
            ciudad="CDMX",
            temperatura=clima["temperature"],
            viento=clima["windspeed"],
        )

        # 3. Load (Guardar en almacenamiento persistente)
        almacen = AlmacenClima()
        almacen.guardar_registro(registro)

        print(
            f"[{registro.fecha_hora}] {registro.ciudad}: "
            f"{registro.temperatura}°C | Viento: {registro.viento} km/h "
            f"(Total registros: {len(almacen.registros)})"
        )
    except requests.exceptions.RequestException as error:
        print(f"Error al consultar la API: {error}")


if __name__ == "__main__":
    ejecutar_pipeline_clima()