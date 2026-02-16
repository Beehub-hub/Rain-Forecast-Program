import requests
import json
import os
import datetime

class WeatherForecast:
    def __init__(self, filename="weather_data.json"):
        self.filename = filename
        if os.path.exists(filename):
            with open(filename, "r") as f:
                self._data = json.load(f)
        else:
            self._data = {}

    def __setitem__(self, date_str, forecast):
        self._data[date_str] = forecast
        with open(self.filename, "w") as f:
            json.dump(self._data, f)

    def __getitem__(self, date_str):
        return self._data.get(date_str, None)

    def __iter__(self):
        return iter(self._data)

    def items(self):
        for date_str, forecast in self._data.items():
            yield date_str, forecast

    def fetch_forecast(self, date_str, latitude, longitude):
        if date_str in self._data:
            print("Using cached data...")
            return self._data[date_str]

        url = (
            f"https://api.open-meteo.com/v1/forecast?"
            f"latitude={latitude}&longitude={longitude}&"
            "daily=precipitation_sum&timezone=Europe%2FLondon&"
            f"start_date={date_str}&end_date={date_str}"
        )

        try:
            response = requests.get(url)
            response.raise_for_status()
            result = response.json()
            forecast_value = result["daily"]["precipitation_sum"][0]
        except (requests.RequestException, KeyError, IndexError):
            forecast_value = None

        self[date_str] = forecast_value
        return forecast_value


# ====================== MAIN PROGRAM ======================

LATITUDE = 51.5074
LONGITUDE = -0.1278

weather_forecast = WeatherForecast()

date_input = input("Enter date (YYYY-mm-dd) or press Enter for tomorrow: ")

if date_input == "":
    user_date = (datetime.date.today() + datetime.timedelta(days=1)).strftime("%Y-%m-%d")
else:
    try:
        datetime.datetime.strptime(date_input, "%Y-%m-%d")
        user_date = date_input
    except ValueError:
        print("Invalid date format.")
        exit()

precipitation_value = weather_forecast.fetch_forecast(user_date, LATITUDE, LONGITUDE)

if precipitation_value is None or precipitation_value < 0:
    print("I don't know")
elif precipitation_value == 0.0:
    print("It will not rain")
else:
    print(f"It will rain. Expected precipitation: {precipitation_value} mm")

# Iterate safely without shadowing outer variables
print("\nAll saved forecasts:")
for forecast_date in weather_forecast:
    print(forecast_date, weather_forecast[forecast_date])

print("\nUsing items():")
for forecast_date, forecast_val in weather_forecast.items():
    print(forecast_date, forecast_val)

