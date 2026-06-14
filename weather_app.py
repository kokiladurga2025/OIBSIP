import requests

API_KEY = "6c438a63d7744d41bed64651261406"

city = input("Enter city name: ")

url = f"http://api.weatherapi.com/v1/current.json?key={API_KEY}&q={city}"

response = requests.get(url)
data = response.json()

print("\nWeather Report")
print("City:", data["location"]["name"])
print("Temperature:", data["current"]["temp_c"], "°C")
print("Humidity:", data["current"]["humidity"], "%")
print("Condition:", data["current"]["condition"]["text"])
input("Press Enter to exit")
