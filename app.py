from flask import Flask, render_template, request
from models import Weather
import requests
import datetime

app = Flask(__name__)

ICON_MAP = {
    0: "clear-day-fill",
    1: "partly-cloudy-day-fill",
    2: "partly-cloudy-day-fill",
    3: "overcast-fill",

    45: "fog-fill",
    48: "fog-fill",

    51: "overcast-drizzle-fill",
    53: "overcast-drizzle-fill",
    55: "overcast-drizzle-fill",

    61: "overcast-rain-fill",
    63: "overcast-rain-fill",
    65: "overcast-rain-fill",

    71: "overcast-snow-fill",
    73: "overcast-snow-fill",
    75: "overcast-snow-fill",

    80: "overcast-rain-fill",
    81: "overcast-rain-fill",
    82: "overcast-rain-fill",

    95: "thunderstorms-fill"
}


@app.route("/", methods=["GET", "POST"])
def index():

    if request.method == "POST":
        try:
            city = request.form["city"]
            # گرفتن مختصات شهر
            geo = requests.get(
                "https://geocoding-api.open-meteo.com/v1/search",
                params={
                    "name": city,
                    "count": 1,
                    "language": "en",
                    "format": "json"
                }
            ).json()
            result = geo["results"][0]
            latitude = result["latitude"]
            longitude = result["longitude"]
            # گرفتن اطلاعات هوا
            weather = requests.get(
                "https://api.open-meteo.com/v1/forecast",
                params={
                    "latitude": latitude,
                    "longitude": longitude,
                    "current": [
                        "temperature_2m",
                        "relative_humidity_2m",
                        "surface_pressure",
                        "weather_code"
                    ]
                }
            ).json()
            current = weather["current"]
            temp = current["temperature_2m"]
            humidity = current["relative_humidity_2m"]
            pressure = current["surface_pressure"]
            weather_code = current["weather_code"]

            icon = ICON_MAP.get(weather_code, "clear-day-fill")
            time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
            data = {
                "city": city.title(),
                "temp": temp,
                "humidity": humidity,
                "pressure": pressure,
                "time": time,
                "icon": icon
            }

            Weather.create(
                city=city.title(),
                temp=temp,
                humidity=humidity,
                pressure=pressure,
                time=datetime.datetime.now(),
                icon=icon
            )

            return render_template("index.html",data=data)

        except Exception:
            return render_template("index.html",err="City not found!")

    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)
