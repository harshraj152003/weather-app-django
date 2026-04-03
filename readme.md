# 🌦️ SkyCast Pro - Real-time Weather Dashboard

SkyCast Pro is a modern, high-performance weather application built with **Django** and **Tailwind CSS**. It provides real-time weather data including temperature, humidity, and wind speed using the OpenWeatherMap API, featuring a fully responsive glassmorphism UI.

## 🚀 Features
- **Dynamic Backgrounds:** UI atmosphere changes based on current weather conditions (Clear, Clouds, Rain).
- **Glassmorphism UI:** Modern, frosted-glass design optimized for all devices.
- **Real-time Data:** Fetches live data from OpenWeatherMap API.
- **Responsive Design:** Seamless experience on Mobile, Tablet, and Desktop.
- **Fast Performance:** Managed with `uv` for ultra-fast dependency resolution.

## 🛠️ Tech Stack
- **Backend:** Python, Django
- **Frontend:** Tailwind CSS, JavaScript (ES6+)
- **API:** OpenWeatherMap API
- **Environment Management:** `uv`

---

## ⚙️ Installation & Setup

Follow these steps to get the project running locally.

### 1. Clone the Repository
```bash
git clone [https://github.com/harshraj152003/weather-app-django.git](https://github.com/harshraj152003/weather-app-django.git)
```

### 2. Create Virtual Environment (using uv)
I used uv for faster dependency management. If you don't have it, install it via curl -LsSf https://astral.sh/uv/install.sh | sh.

# Create the environment
```bash
uv venv
```

# Activate it (macOS/Linux)
```bash
source .venv/bin/activate
```


# Activate it (Windows)
```bash
.venv\Scripts\activate
```

### 3. Install Dependencies
```bash
uv pip install django requests python-dotenv
```

### 4. Setup API Key
Create a .env file in the root directory and add your OpenWeather API Key:
WEATHER_API_KEY=your_api_key_here

### 5. Run the Server
```bash
python manage.py runserver
```
Visit http://127.0.0.1:8000 in your browser.
