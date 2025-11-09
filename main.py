import requests

city = input("\nEnter the city name for weather forecast: ")
url = "https://wttr.in/{}".format(city)
try:
    res = requests.get(url)
    print(res.text)
except:
    print("Error occurred Please try again later...")