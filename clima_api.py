import requests


def obtener_clima_cdmx():
    url = "https://api.open-meteo.com/v1/forecast"
    parametros = {
        "latitude": 19.4326,
        "longitude": -99.1332,
        "current_weather": True,
    }

    try:
        respuesta = requests.get(url, params=parametros, timeout=10)
        respuesta.raise_for_status()
        datos = respuesta.json()
        clima = datos["current_weather"]

        temperatura = clima["temperature"]
        viento = clima["windspeed"]
        print(f"Clima actual en CDMX: {temperatura}°C | Viento: {viento} km/h")
    except requests.exceptions.RequestException as error:
        print(f"Error al consultar la API: {error}")


if __name__ == "__main__":
    obtener_clima_cdmx()