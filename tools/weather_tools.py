from mcp.server.fastmcp import FastMCP
from utils.wheater_utils import make_nws_request, format_alert, NWS_API_BASE

# Inicializar MCP
mcp = FastMCP("weather")

# 1ra Tool
@mcp.tool()
async def get_alerts(state: str) -> str:    
    """
        Esta herramienta es para obtener alertas activas en un estado de EEUU.

        PARA ACTIVAR LAS ALERTAS DEBES SIMPLIFICAR EL NOMBRE DEL ESTADO A 2 LETRAS,
        EJEMPLO:
        CALIFORNIA -> CA
        FLORIDA - FL
    """
    # Eliminar espacio y convertir en mayusculas
    state_key = state.strip().upper()
    # URL que se le hara request
    url =  f"{NWS_API_BASE}/alerts/active/area/{state_key}"
    # Hacer request
    data = await make_nws_request(url)

    # Validaciones que verifican la clave "features"
    if not data or "features" not in data:
        return "Unable to fetch alerts or not Alerts found."
    if not data["features"]:
        return "No active alert for this state."
    
    # Dar formato a las alertas
    alerts = [ format_alert(feature) for feature in data["features"]]
    return "\n---\n".join(alerts)

# 2da tool
@mcp.tool()
async def get_forecast(latitude:float, longitude:float) -> str:
    """
    Esta tool es para traer pronóstico del clima según una latitud y longitud.

    USAR CUANDO SE SOLICITE EL PRONÓSTICO DEL CLIMA DE UN ESTADO.
    """
    # URL que se le hara request
    url = f"{NWS_API_BASE}/points/{latitude},{longitude}"
    # Hacer request
    data = await make_nws_request(url)

    # Validación que verifica si data esta vacio
    if not data:
        return "Unable to fetch forescast data for this location."
    
    # Sacar url de la clave "forecast" en data
    forecast_url = data["properties"]["forecast"]
    # Hacer request
    forecast_data = await make_nws_request(forecast_url)

    # Validación que verifica si forecast esta vacio
    if not forecast_data:
        return "Unable to fetch detailed forecats"

    # Sacar los periodos
    periods = forecast_data["properties"]["periods"]
    # Se inicializa la lista de pronósticos
    forecasts = []
    # Recorrer los primeros 5 elementos 
    for period in periods[:5]:
        # Dar formato a cada pronóstico
        forecast = f""""
            {period['name']}:
            Temperature: {period['temperature']}°{period['temperatureUnit']}
            Wind: {period['windSpeed']} { period['windDirection']}
            Forecast: {period['detailedForecast']}
        """
        # Insertar en la lista de pronóstico 
        forecasts.append(forecast)
        
    return "\n---\n".join(forecasts)