import requests
import matplotlib.pyplot as plt

API_KEY = "YOUR_API_KEY"   # OpenWeatherMap se lo
CITY = "Mumbai"

url = f"https://api.openweathermap.org/data/2.5/forecast?q={CITY}&appid={API_KEY}&units=metric"
data = requests.get(url).json()

temps = []
dates = []

for item in data["list"][:8]:  # next 24 hours
    temps.append(item["main"]["temp"])
    dates.append(item["dt_txt"])

plt.plot(dates, temps, marker='o')
plt.xticks(rotation=45)
plt.title("24 Hour Temperature Forecast")
plt.xlabel("Time")
plt.ylabel("Temperature (°C)")
plt.tight_layout()
plt.show()
