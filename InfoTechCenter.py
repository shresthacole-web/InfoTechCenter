
import tkinter as tk
from tkinter import messagebox
import urllib.request
import urllib.parse
import json
import threading
from datetime import datetime

# ==========================================
# LUXURY CAR WEATHER DASHBOARD
# ==========================================

root = tk.Tk()
root.title("Luxury Car Weather System")
root.geometry("1200x800")
root.minsize(950, 650)
root.configure(bg="#080808")

# ==========================================
# WEATHER THEMES
# ==========================================

THEMES = {
    "sunny": {
        "bg": "#080808",
        "panel": "#171717",
        "panel2": "#222222",
        "text": "#FFFFFF",
        "muted": "#AAAAAA",
        "accent": "#E5B94F"
    },
    "rainy": {
        "bg": "#080D16",
        "panel": "#111D2B",
        "panel2": "#1B2B3D",
        "text": "#FFFFFF",
        "muted": "#A5B5C8",
        "accent": "#65B9E8"
    },
    "snowy": {
        "bg": "#101820",
        "panel": "#1C2935",
        "panel2": "#293B4C",
        "text": "#FFFFFF",
        "muted": "#B8C9D8",
        "accent": "#A8E3FF"
    },
    "cloudy": {
        "bg": "#101010",
        "panel": "#202020",
        "panel2": "#303030",
        "text": "#FFFFFF",
        "muted": "#AAAAAA",
        "accent": "#B5B5B5"
    },
    "night": {
        "bg": "#05050B",
        "panel": "#10101B",
        "panel2": "#1B1B2B",
        "text": "#FFFFFF",
        "muted": "#9999BB",
        "accent": "#9B9BFF"
    }
}

theme = THEMES["sunny"]

# ==========================================
# WEATHER CODES
# ==========================================

WEATHER_CODES = {
    0: ("Clear Sky", "☀"),
    1: ("Mainly Clear", "🌤"),
    2: ("Partly Cloudy", "⛅"),
    3: ("Overcast", "☁"),
    45: ("Foggy", "🌫"),
    48: ("Foggy", "🌫"),
    51: ("Light Drizzle", "🌧"),
    53: ("Drizzle", "🌧"),
    55: ("Heavy Drizzle", "🌧"),
    61: ("Light Rain", "🌦"),
    63: ("Rain", "🌧"),
    65: ("Heavy Rain", "🌧"),
    71: ("Light Snow", "🌨"),
    73: ("Snow", "❄"),
    75: ("Heavy Snow", "❄"),
    77: ("Snow Grains", "❄"),
    80: ("Rain Showers", "🌦"),
    81: ("Rain Showers", "🌧"),
    82: ("Heavy Showers", "🌧"),
    85: ("Snow Showers", "🌨"),
    86: ("Heavy Snow Showers", "❄"),
    95: ("Thunderstorm", "⛈"),
    96: ("Thunderstorm", "⛈"),
    99: ("Heavy Thunderstorm", "⛈")
}


def weather_description(code):
    return WEATHER_CODES.get(code, ("Unknown", "🌤"))


def choose_theme(code, is_day):

    if not is_day:
        return THEMES["night"]

    if code in [71, 73, 75, 77, 85, 86]:
        return THEMES["snowy"]

    if code in [
        51, 53, 55, 61, 63, 65,
        80, 81, 82, 95, 96, 99
    ]:
        return THEMES["rainy"]

    if code in [2, 3, 45, 48]:
        return THEMES["cloudy"]

    return THEMES["sunny"]


# ==========================================
# MAIN HEADER
# ==========================================

header = tk.Frame(root, bg="#080808")
header.pack(fill="x", padx=30, pady=20)

tk.Label(
    header,
    text="◉  MOTOR SYSTEM",
    font=("Arial", 16, "bold"),
    fg="white",
    bg="#080808"
).pack(side="left")

tk.Label(
    header,
    text="PERSONAL INFOTAINMENT",
    font=("Arial", 10),
    fg="#888888",
    bg="#080808"
).pack(side="right")

tk.Frame(
    root,
    bg="#444444",
    height=1
).pack(fill="x", padx=30)


# ==========================================
# TITLE
# ==========================================

title_frame = tk.Frame(root, bg="#080808")
title_frame.pack(fill="x", padx=35, pady=20)

tk.Label(
    title_frame,
    text="WEATHER CENTER",
    font=("Arial", 25, "bold"),
    fg="white",
    bg="#080808"
).pack(anchor="w")

tk.Label(
    title_frame,
    text="LIVE WEATHER  •  5 DAY FORECAST",
    font=("Arial", 10),
    fg="#888888",
    bg="#080808"
).pack(anchor="w", pady=5)


# ==========================================
# CITY SEARCH
# ==========================================

search_frame = tk.Frame(root, bg="#080808")
search_frame.pack(fill="x", padx=35, pady=10)

city_entry = tk.Entry(
    search_frame,
    font=("Arial", 13),
    bg="#202020",
    fg="white",
    insertbackground="white",
    relief="flat",
    width=35
)

city_entry.pack(side="left", ipady=12, padx=(0, 12))
city_entry.insert(0, "Kalamazoo, Michigan")


# ==========================================
# WEATHER CONTENT
# ==========================================

content = tk.Frame(root, bg="#080808")
content.pack(fill="both", expand=True, padx=35, pady=10)


# ==========================================
# CURRENT WEATHER PANEL
# ==========================================

current_panel = tk.Frame(
    content,
    bg=theme["panel"],
    padx=25,
    pady=20
)

current_panel.pack(fill="x", pady=(0, 18))

current_top = tk.Frame(
    current_panel,
    bg=theme["panel"]
)

current_top.pack(fill="x")

current_left = tk.Frame(
    current_top,
    bg=theme["panel"]
)

current_left.pack(side="left", fill="both", expand=True)

current_right = tk.Frame(
    current_top,
    bg=theme["panel"]
)

current_right.pack(side="right", padx=20)


location_label = tk.Label(
    current_left,
    text="WAITING FOR LOCATION",
    font=("Arial", 12, "bold"),
    fg=theme["muted"],
    bg=theme["panel"]
)

location_label.pack(anchor="w")


temperature_label = tk.Label(
    current_left,
    text="--°F",
    font=("Arial", 55, "bold"),
    fg="white",
    bg=theme["panel"]
)

temperature_label.pack(anchor="w")


condition_label = tk.Label(
    current_left,
    text="Loading weather...",
    font=("Arial", 15),
    fg=theme["muted"],
    bg=theme["panel"]
)

condition_label.pack(anchor="w")


weather_icon = tk.Label(
    current_right,
    text="🌤",
    font=("Arial", 65),
    fg="white",
    bg=theme["panel"]
)

weather_icon.pack()


# ==========================================
# WEATHER DETAILS
# ==========================================

details_frame = tk.Frame(
    current_panel,
    bg=theme["panel"]
)

details_frame.pack(fill="x", pady=(20, 0))

details = []

for heading, value in [
    ("FEELS LIKE", "--°F"),
    ("HUMIDITY", "--%"),
    ("WIND SPEED", "-- mph")
]:

    box = tk.Frame(
        details_frame,
        bg=theme["panel2"],
        padx=15,
        pady=12
    )

    box.pack(
        side="left",
        fill="both",
        expand=True,
        padx=5
    )

    tk.Label(
        box,
        text=heading,
        font=("Arial", 9, "bold"),
        fg=theme["muted"],
        bg=theme["panel2"]
    ).pack(anchor="w")

    value_label = tk.Label(
        box,
        text=value,
        font=("Arial", 19, "bold"),
        fg="white",
        bg=theme["panel2"]
    )

    value_label.pack(anchor="w", pady=5)

    details.append(value_label)


# ==========================================
# FIVE DAY FORECAST
# ==========================================

forecast_title = tk.Frame(
    content,
    bg="#080808"
)

forecast_title.pack(fill="x", pady=(5, 12))

tk.Label(
    forecast_title,
    text="5 DAY FORECAST",
    font=("Arial", 15, "bold"),
    fg="white",
    bg="#080808"
).pack(side="left")


forecast_frame = tk.Frame(
    content,
    bg="#080808"
)

forecast_frame.pack(fill="x")

forecast_cards = []

for i in range(5):

    card = tk.Frame(
        forecast_frame,
        bg=theme["panel"],
        padx=10,
        pady=15
    )

    card.pack(
        side="left",
        fill="both",
        expand=True,
        padx=5
    )

    day = tk.Label(
        card,
        text="---",
        font=("Arial", 10, "bold"),
        fg=theme["muted"],
        bg=theme["panel"]
    )

    day.pack(pady=5)

    icon = tk.Label(
        card,
        text="🌤",
        font=("Arial", 27),
        fg="white",
        bg=theme["panel"]
    )

    icon.pack(pady=5)

    high = tk.Label(
        card,
        text="--°",
        font=("Arial", 17, "bold"),
        fg="white",
        bg=theme["panel"]
    )

    high.pack()

    low = tk.Label(
        card,
        text="--°",
        font=("Arial", 11),
        fg=theme["muted"],
        bg=theme["panel"]
    )

    low.pack(pady=3)

    precipitation = tk.Label(
        card,
        text="",
        font=("Arial", 9, "bold"),
        fg=theme["accent"],
        bg=theme["panel"]
    )

    precipitation.pack(pady=5)

    forecast_cards.append({
        "card": card,
        "day": day,
        "icon": icon,
        "high": high,
        "low": low,
        "precipitation": precipitation
    })


# ==========================================
# STATUS BAR
# ==========================================

status_label = tk.Label(
    root,
    text="WEATHER SYSTEM READY",
    font=("Arial", 9),
    fg="#888888",
    bg="#080808"
)

status_label.pack(pady=12)


# ==========================================
# SEARCH BUTTON
# ==========================================

def search_weather():

    city = city_entry.get().strip()

    if not city:
        messagebox.showwarning(
            "Missing City",
            "Please enter a city name."
        )
        return

    search_button.config(
        state="disabled",
        text="SEARCHING..."
    )

    status_label.config(
        text="CONNECTING TO WEATHER SYSTEM..."
    )

    threading.Thread(
        target=fetch_weather,
        args=(city,),
        daemon=True
    ).start()


search_button = tk.Button(
    search_frame,
    text="SEARCH LOCATION →",
    command=search_weather,
    font=("Arial", 11, "bold"),
    fg="#080808",
    bg=theme["accent"],
    activebackground="white",
    relief="flat",
    cursor="hand2",
    padx=18,
    pady=10
)

search_button.pack(side="left")

city_entry.bind(
    "<Return>",
    lambda event: search_weather()
)


# ==========================================
# CHANGE THEME
# ==========================================

def update_theme(new_theme):

    global theme
    theme = new_theme

    root.configure(bg=theme["bg"])

    content.configure(bg=theme["bg"])
    title_frame.configure(bg=theme["bg"])
    search_frame.configure(bg=theme["bg"])
    forecast_title.configure(bg=theme["bg"])
    forecast_frame.configure(bg=theme["bg"])

    current_panel.configure(bg=theme["panel"])
    current_top.configure(bg=theme["panel"])
    current_left.configure(bg=theme["panel"])
    current_right.configure(bg=theme["panel"])
    details_frame.configure(bg=theme["panel"])

    location_label.configure(
        bg=theme["panel"],
        fg=theme["muted"]
    )

    temperature_label.configure(
        bg=theme["panel"],
        fg=theme["text"]
    )

    condition_label.configure(
        bg=theme["panel"],
        fg=theme["muted"]
    )

    weather_icon.configure(
        bg=theme["panel"],
        fg=theme["text"]
    )

    for box in details_frame.winfo_children():

        box.configure(bg=theme["panel2"])

        widgets = box.winfo_children()

        widgets[0].configure(
            bg=theme["panel2"],
            fg=theme["muted"]
        )

        widgets[1].configure(
            bg=theme["panel2"],
            fg=theme["text"]
        )

    for item in forecast_cards:

        item["card"].configure(bg=theme["panel"])

        for key in [
            "day", "icon", "high", "low", "precipitation"
        ]:

            item[key].configure(
                bg=theme["panel"],
                fg=(
                    theme["accent"]
                    if key == "precipitation"
                    else theme["muted"]
                    if key in ["day", "low"]
                    else theme["text"]
                )
            )

    search_button.configure(
        bg=theme["accent"],
        activebackground=theme["text"]
    )

    status_label.configure(
        bg=theme["bg"],
        fg=theme["muted"]
    )


# ==========================================
# GET WEATHER DATA
# ==========================================

def get_json(url, parameters):

    query = urllib.parse.urlencode(parameters)

    full_url = url + "?" + query

    request = urllib.request.Request(
        full_url,
        headers={
            "User-Agent": "LuxuryCarWeatherDashboard/1.0"
        }
    )

    with urllib.request.urlopen(
        request,
        timeout=15
    ) as response:

        return json.loads(
            response.read().decode("utf-8")
        )


# ==========================================
# FETCH WEATHER
# ==========================================

def fetch_weather(city):

    try:

        geo_data = get_json(
            "https://geocoding-api.open-meteo.com/v1/search",
            {
                "name": city,
                "count": 1,
                "language": "en",
                "format": "json"
            }
        )

        if not geo_data.get("results"):
            raise ValueError(
                "City not found. Check the spelling."
            )

        place = geo_data["results"][0]

        latitude = place["latitude"]
        longitude = place["longitude"]

        city_name = place["name"]
        country = place.get("country", "")

        data = get_json(
            "https://api.open-meteo.com/v1/forecast",
            {
                "latitude": latitude,
                "longitude": longitude,

                "current": (
                    "temperature_2m,"
                    "relative_humidity_2m,"
                    "apparent_temperature,"
                    "is_day,"
                    "weather_code,"
                    "wind_speed_10m"
                ),

                "daily": (
                    "weather_code,"
                    "temperature_2m_max,"
                    "temperature_2m_min,"
                    "precipitation_probability_max,"
                    "rain_sum,"
                    "showers_sum,"
                    "snowfall_sum"
                ),

                "temperature_unit": "fahrenheit",
                "wind_speed_unit": "mph",
                "timezone": "auto",
                "forecast_days": 5
            }
        )

        root.after(
            0,
            lambda: display_weather(
                data,
                city_name,
                country
            )
        )

    except Exception as error:

        error_message = str(error)

        root.after(
            0,
            lambda: weather_error(error_message)
        )


# ==========================================
# DISPLAY WEATHER
# ==========================================

def display_weather(data, city, country):

    current = data["current"]
    daily = data["daily"]

    code = current["weather_code"]
    is_day = current["is_day"]

    description, icon = weather_description(code)

    # Automatic theme

    new_theme = choose_theme(code, is_day)

    update_theme(new_theme)

    # Current weather

    location_label.config(
        text=f"{city.upper()}, {country.upper()}"
    )

    temperature_label.config(
        text=f"{round(current['temperature_2m'])}°F"
    )

    condition_label.config(
        text=description
    )

    weather_icon.config(
        text=icon
    )

    # Weather details

    details[0].config(
        text=f"{round(current['apparent_temperature'])}°F"
    )

    details[1].config(
        text=f"{current['relative_humidity_2m']}%"
    )

    details[2].config(
        text=f"{round(current['wind_speed_10m'])} mph"
    )

    # Five-day forecast

    for i in range(5):

        date = datetime.strptime(
            daily["time"][i],
            "%Y-%m-%d"
        )

        forecast_code = daily["weather_code"][i]

        forecast_description, forecast_icon = (
            weather_description(forecast_code)
        )

        high = round(daily["temperature_2m_max"][i])
        low = round(daily["temperature_2m_min"][i])

        rain = daily["rain_sum"][i] or 0
        showers = daily["showers_sum"][i] or 0
        snow = daily["snowfall_sum"][i] or 0

        chance = daily["precipitation_probability_max"][i]

        item = forecast_cards[i]

        item["day"].config(
            text=date.strftime("%a").upper()
        )

        item["icon"].config(
            text=forecast_icon
        )

        item["high"].config(
            text=f"{high}°"
        )

        item["low"].config(
            text=f"{low}°"
        )

        # Show precipitation chance only when rain or snow is forecast

        if snow > 0:
            precipitation_text = f"❄ Snow: {chance}%"

        elif rain > 0 or showers > 0:
            precipitation_text = f"🌧 Rain: {chance}%"

        else:
            precipitation_text = ""

        item["precipitation"].config(
            text=precipitation_text
        )

    status_label.config(
        text="LIVE WEATHER UPDATED  •  OPEN-METEO"
    )

    search_button.config(
        state="normal",
        text="SEARCH LOCATION →"
    )


# ==========================================
# ERROR HANDLING
# ==========================================

def weather_error(error):

    search_button.config(
        state="normal",
        text="SEARCH LOCATION →"
    )

    status_label.config(
        text="WEATHER UPDATE FAILED"
    )

    messagebox.showerror(
        "Weather Error",
        f"Could not retrieve weather.\n\n{error}"
    )


# ==========================================
# AUTOMATIC WEATHER REFRESH
# ==========================================

def automatic_refresh():

    city = city_entry.get().strip()

    if city:

        threading.Thread(
            target=fetch_weather,
            args=(city,),
            daemon=True
        ).start()

    root.after(
        900000,
        automatic_refresh
    )


# ==========================================
# START APPLICATION
# ==========================================

root.after(500, search_weather)

root.after(
    900000,
    automatic_refresh
)

root.mainloop()
