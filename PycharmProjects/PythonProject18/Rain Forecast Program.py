import datetime
import requests
import os

# Step 1: Ask for date
date_input = input("Enter a date (YYYY-mm-dd), or leave empty for tomorrow: ").strip()
searched_date = (datetime.date.today() + datetime.timedelta(days=1)).isoformat() if not date_input else date_input

# Step 2: Check if result is in log file
log_file = "weather_log.txt"
weather_result = None

if os.path.exists(log_file):
    with open(log_file, "r") as f:
        for line in f:
            if line.startswith(searched_date):
                weather_result = line.strip().split(": ")[1]
                break

# Step 3: Call API if no saved result
if not weather_result:
    latitude = 51.5074   # London latitude
    longitude = -0.1278  # London longitude
    api_url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&daily=precipitation_sum&timezone=Europe%2FLondon&start_date={searched_date}&end_date={searched_date}"

    try:
        response = requests.get(api_url)
        data = response.json()
        precip = data["daily"]["precipitation_sum"][0]

        if precip > 0:
            weather_result = f"It will rain ({precip} mm)"
        elif precip == 0:
            weather_result = "It will not rain"
        else:
            weather_result = "I don't know"
    except Exception:
        weather_result = "I don't know"

# Step 4: Save result to log file
if not os.path.exists(log_file):
    # If file doesn't exist, create it
    with open(log_file, "w") as f:
        f.write(f"{searched_date}: {weather_result}\n")
else:
    # Append only if the date is not already recorded
    with open(log_file, "r") as f:
        lines = f.readlines()
    if not any(searched_date in line for line in lines):
        with open(log_file, "a") as f:
            f.write(f"{searched_date}: {weather_result}\n")
# Step 5: Print the result
print(f"Weather for {searched_date}: {weather_result}")
