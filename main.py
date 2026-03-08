import requests

# get cordinates fro a given location name
def get_location_coordinates(location_name):
    """Get latitude and longitude for a location using Open-Meteo Geocoding API"""
    geocoding_url = "https://geocoding-api.open-meteo.com/v1/search"
    params = {
        "name": location_name,
        "count": 10,
        "language": "en",
        "format": "json",
        "countryCode": "UG"
    }
    
    response = requests.get(geocoding_url, params=params)
    data = response.json()
    
    if "results" not in data or len(data["results"]) == 0:
        raise ValueError(f"Location '{location_name}' not found")
    
    # get the first result
    result = data["results"][0]

    return result["latitude"], result["longitude"]


# get weather forcast for a given location cordinates for 16 days ahead
def get_weather_forecast(latitude, longitude):
    """Fetch weather data from Open-Meteo API for 16 days ahead"""
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "daily": "temperature_2m_mean",
        "forecast_days": 16
    }
    
    response = requests.get(url, params=params)
    return response.json()


# get seasonal weather forcast for a given location cordinates for 7 months ahead
def get_seasonal_weather_forecast(latitude, longitude):
    """Fetch seasonal weather data from Open-Meteo API for 7 months ahead"""
    url = "https://seasonal-api.open-meteo.com/v1/seasonal"
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "daily": "temperature_2m_max",
        "forecast_days": 210  # 7 months (approximately)
    }
    
    response = requests.get(url, params=params)
    return response.json()


if __name__ == "__main__":
	location_name = input("Enter a location name: ")
	
	try:
		latitude, longitude = get_location_coordinates(location_name)
		print(f"Coordinates for {location_name}: Latitude={latitude}, Longitude={longitude}")
		
		weather_forecast = get_weather_forecast(latitude, longitude)
		print("Weather Forecast for 16 days ahead:")
		print(weather_forecast)
		
		# seasonal_forecast = get_seasonal_weather_forecast(latitude, longitude)
		# print("Seasonal Weather Forecast for 7 months ahead:")
		# print(seasonal_forecast)
		
	except ValueError as e:
		print(e)

