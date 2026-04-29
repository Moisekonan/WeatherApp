from django.shortcuts import render
from django.contrib import messages
import requests
import datetime


def home(request):
    if request.method == 'POST':
        city = request.POST.get('city')
    else:
        city = 'Abidjan'

    API_KEY = '07c0509cec90b3ac46f53cb0df0c503c'

    url = f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}'
    PARAMS = {'units': 'metric'}

    # Default image (fallback)
    image_url = "https://images.pexels.com/photos/3008509/pexels-photo-3008509.jpeg"

    try:
        response = requests.get(url, params=PARAMS)
        data = response.json()

        # Check if API returned error
        if data.get("cod") != 200:
            raise Exception(data.get("message", "City not found"))

        description = data['weather'][0]['description']
        icon = data['weather'][0]['icon']
        temp = data['main']['temp']
        day = datetime.date.today()

        return render(request, 'weatherapp/index.html', {
            'description': description,
            'icon': icon,
            'temp': temp,
            'day': day,
            'city': city,
            'exception_occurred': False,
            'image_url': image_url
        })

    except Exception as e:
        messages.error(request, f"Error: {e}")

        return render(request, 'weatherapp/index.html', {
            'description': 'clear sky',
            'icon': '01d',
            'temp': 25,
            'day': datetime.date.today(),
            'city': 'Abidjan',
            'exception_occurred': True,
            'image_url': image_url
        })