import requests
from pprint import pprint


latitudine = 44.4268
longitudine = 26.1025


# Adresa API
url = "https://api.open-meteo.com/v1/forecast"




parametri = {
    "latitude": latitudine,
    "longitude": longitudine,
    "current": "temperature_2m",
    "timezone": "Europe/Bucharest"
}




raspuns = requests.get(url, params=parametri)
print (raspuns.request.url)
date = raspuns.json()
pprint(date)


temperatura = date["current"]["temperature_2m"]


print("Vremea in Bucuresti")
print("Temperatura actuala:", temperatura, "°C")