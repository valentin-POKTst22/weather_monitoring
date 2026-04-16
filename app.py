from flask import Flask, render_template_string
import requests

app = Flask(__name__)
API_KEY = "31c33254c6f9e0b00bdf6a26e24e698c"

# Додамо кілька міст для візуалізації
CITIES = ["Ternopil", "Kyiv", "Lviv", "Odesa", "Kharkiv"]

def get_weather_data(city):
    """Отримує дані про погоду з API для конкретного міста."""
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    try:
        response = requests.get(url)
        if response.status_code == 200:
            return response.json()
    except Exception as e:
        print(f"Помилка для міста {city}:", e)
    return None

# HTML-шаблон для візуалізації
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="uk">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Візуалізація кліматичних даних</title>
    <style>
        body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; padding: 30px; background-color: #f4f7f6; color: #333; }
        .dashboard { max-width: 800px; margin: 0 auto; background: white; padding: 20px; border-radius: 10px; box-shadow: 0 4px 8px rgba(0,0,0,0.1); }
        h1 { text-align: center; color: #2c3e50; }
        .city-card { border-left: 4px solid #3498db; background: #ecf0f1; margin: 15px 0; padding: 15px; border-radius: 4px; display: flex; align-items: center; }
        .city-info { width: 30%; font-weight: bold; font-size: 1.1em; }
        .bar-container { width: 70%; background: #ddd; border-radius: 20px; overflow: hidden; position: relative; height: 25px; }
        .bar { height: 100%; display: flex; align-items: center; padding-left: 10px; color: white; font-weight: bold; white-space: nowrap; }
    </style>
</head>
<body>
    <div class="dashboard">
        <h1>Кліматичний Дашборд (API ОпенВезер)</h1>
        <p>Поточні температурні показники та вологість.</p>
        
        {% for data in weather_list %}
            <div class="city-card">
                <div class="city-info">
                    {{ data.name }} <br>
                    <small style="font-weight: normal; color: #666;">{{ data.desc|capitalize }} | Вол: {{ data.humidity }}%</small>
                </div>
                <div class="bar-container">
                    {# Визначаємо колір бару в залежності від температури #}
                    {% set temp = data.temp %}
                    {% if temp < 5 %}
                        {% set color = '#3498db' %} {# Синій для холоду #}
                    {% elif temp < 15 %}
                        {% set color = '#f1c40f' %} {# Жовтий для прохолоди #}
                    {% else %}
                        {% set color = '#e74c3c' %} {# Червоний для тепла #}
                    {% endif %}
                    
                    {# Проста логіка ширини: 50px + температура * 10px (для візуалізації) #}
                    <div class="bar" style="width: calc(30% + {{ temp * 2 }}%); background-color: {{ color }};">
                        {{ temp }} °C
                    </div>
                </div>
            </div>
        {% endfor %}
    </div>
</body>
</html>
"""

@app.route('/')
def dashboard():
    weather_list = []
    for city in CITIES:
        data = get_weather_data(city)
        if data:
            weather_list.append({
                "name": data["name"],
                "temp": round(data["main"]["temp"]),
                "humidity": data["main"]["humidity"],
                "desc": data["weather"][0]["description"]
            })
    return render_template_string(HTML_TEMPLATE, weather_list=weather_list)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)