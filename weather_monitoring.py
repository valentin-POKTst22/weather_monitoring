import requests
API_KEY = ""
CITY = "Ternopil"

def get_weather(city):
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    try:
        response = requests.get(url)
        data = response.json()
        if response.status_code != 200:
            print("Помилка отримання даних:", data)
            return
        temp = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        description = data["weather"][0]["description"]
        print(f"Погода в місті {city}:")
        print(f"Температура: {temp}°C")
        print(f"Вологість: {humidity}%")
        print(f"Опис: {description}")

    except Exception as e:
        print("Помилка:", e)

if __name__ == "__main__":
    get_weather(CITY)