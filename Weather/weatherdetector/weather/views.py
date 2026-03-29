from django.shortcuts import render
import json
import urllib.request

def index(request):
    if request.method == 'POST':
        city = request.POST['city']

        try:
            url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&units=metric&appid=cb771e45ac79a4e8e2205c0ce66ff633"
            res = urllib.request.urlopen(url).read()
            json_data = json.loads(res)

            data = {
                "country_code": str(json_data['sys']['country']),
                "coordinate": str(json_data['coord']['lon']) + ', ' + str(json_data['coord']['lat']),
                "temp": str(json_data['main']['temp']) + ' °C',
                "pressure": str(json_data['main']['pressure']),
                "humidity": str(json_data['main']['humidity']),
                "description": str(json_data['weather'][0]['description']),
            }

        except:
            data = {"error": "City not found or API error"}

    else:
        city = ''
        data = {}

    return render(request, 'index.html', {'city': city, 'data': data})