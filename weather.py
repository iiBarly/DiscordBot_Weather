import requests


def get_weather(city):
    API_key = "**************************"
    base_url = "https://api.weatherapi.com/v1/current.json?"
    full_url = base_url+"key="+API_key+"&q="+city

    response = requests.get(full_url)

    code = response.status_code

    match code:

        case 200:

            data = response.json()
            City = data["location"]["name"]
            weather = data["current"]["condition"]["text"]
            localtime = data["location"]["localtime"]
            temp_c = data["current"]["temp_c"]
            feelslike_c = data["current"]["feelslike_c"]
            humidity = data["current"]["humidity"]
            
            return "City : "+City+'\n'+"Weather : "+weather+'\n'+"Localtime : "+str(localtime)+'\n'+"Temperature : "+str(temp_c)+" ℃"+'\n'+"FeelsLike : "+str(feelslike_c)+" ℃"+'\n'+"Humidity : "+str(humidity)
        case 401:

            print("Invalid API Key")

        case 404:

            print("Wrong URL or City")           