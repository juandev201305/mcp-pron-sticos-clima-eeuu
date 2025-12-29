from typing import Any
import httpx

# URL BASE DE NWS
NWS_API_BASE = "https://api.weather.gov"
# User-Agent para el header
USER_AGENT = "weather-app/1.0"

#Función para enviar request a una url
async def make_nws_request(url: str) -> dict[str, Any] | None:
    # Definición de headers
    headers = {"User-Agent": USER_AGENT, "Accept": "application/geo+json"}

    #  Se inicializa el cliente Http
    async with httpx.AsyncClient() as client:
        try:
            # El cliente hace get a la url con timeout
            response = await client.get(url, headers=headers, timeout=0.30)
            # Obtener estado del response(Para que se capture la excepción)
            response.raise_for_status()
            # Retornar el json
            return response.json()
        except Exception:
            return None 

# Función que da forma a las alertas
def format_alert(feature:dict) ->str :
    # Sacar properties del feature
    props = feature["properties"]
    # Crear formato con las props 
    return f"""
        Event: {props.get('event', "Unknown")}
        Area: {props.get('areaDesc', 'Unknown')}
        Severity: {props.get('severity', 'Unknown')}
        Description: {props.get('description', 'No description')}
        Instructions: {props.get('instruction', 'No specific instruction')}
    """
