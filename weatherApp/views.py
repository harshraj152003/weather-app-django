from django.shortcuts import render
import requests
import datetime
import os
from dotenv import load_dotenv

load_dotenv()

def home(request):
    data = {}
    
    city = request.GET.get('city', 'Muzaffarpur').strip()

    API_KEY = os.getenv('WEATHER_API_KEY')
    url = f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric'
    
    try:
        response = requests.get(url)
        payload = response.json()

        if response.status_code == 200:
            data = {
                'city': payload['name'],
                'weather_description': payload['weather'][0]['description'].capitalize(),
                'weather_icon': payload['weather'][0]['icon'],
                'temp': payload['main']['temp'],
                'humidity': payload['main']['humidity'],
                'wind_speed': payload['wind']['speed'],
                'day': datetime.datetime.now().strftime("%A, %B %d"),
            }
        else:
            data = {'error': payload.get('message', 'City Not Found!')}
            
    except Exception as e:
        data = {'error': 'Could not connect to the API. Check your internet.'}

    return render(request, 'weatherApp/index.html', {'data': data})