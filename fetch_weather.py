import requests

def get_weather_data(city="London"):
    """Fetch weather data using Open-Meteo API (no API key needed)"""
    url = "https://geocoding-api.open-meteo.com/v1/search"
    
    try:
        # First, get the coordinates of the city
        params = {'name': city, 'count': 1, 'language': 'en', 'format': 'json'}
        response = requests.get(url, params=params)
        response.raise_for_status()
        
        location = response.json()['results'][0]
        latitude = location['latitude']
        longitude = location['longitude']
        
        # Now fetch weather data
        weather_url = "https://api.open-meteo.com/v1/forecast"
        weather_params = {
            'latitude': latitude,
            'longitude': longitude,
            'current': 'temperature_2m,weather_code,wind_speed_10m'
        }
        
        weather_response = requests.get(weather_url, params=weather_params)
        weather_response.raise_for_status()
        
        weather_data = weather_response.json()['current']
        
        print(f"Weather in {location['name']}, {location['country']}:")
        print(f"Temperature: {weather_data['temperature_2m']}°C")
        print(f"Wind Speed: {weather_data['wind_speed_10m']} km/h")
        
    except requests.exceptions.RequestException as e:
        print(f"Error fetching weather data: {e}")
    except (KeyError, IndexError) as e:
        print(f"Error parsing response: {e}")

if __name__ == "__main__":
    get_weather_data()
