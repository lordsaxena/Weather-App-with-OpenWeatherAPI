import os
import requests
BASE="https://api.openweathermap.org/data/2.5"
def get_key():
    key=os.getenv("OPENWEATHER_API_KEY")
    if not key:
        key=input("Enter your OpenWeather API key: ").strip()
    return key
def current_weather(city,key):
    res=requests.get(f"{BASE}/weather",params={"q":city,"appid":key,"units":"metric"},timeout=10)
    if res.status_code==401:
        print("Invalid API key.")
        return False
    if res.status_code==404:
        print("City not found.")
        return False
    res.raise_for_status()
    d=res.json()
    print(f"\nWeather in {d['name']}, {d['sys']['country']}")
    print(f"Condition  : {d['weather'][0]['description'].title()}")
    print(f"Temperature: {d['main']['temp']:.1f} C (feels like {d['main']['feels_like']:.1f} C)")
    print(f"Humidity   : {d['main']['humidity']}%")
    print(f"Wind       : {d['wind']['speed']} m/s")
    return True
def forecast(city,key):
    res=requests.get(f"{BASE}/forecast",params={"q":city,"appid":key,"units":"metric"},timeout=10)
    res.raise_for_status()
    items=[i for i in res.json()["list"] if "12:00:00" in i["dt_txt"]]
    print("\nForecast (around noon):")
    for i in items:
        print(f"  {i['dt_txt'][:10]}: {i['main']['temp']:.1f} C, {i['weather'][0]['description']}, humidity {i['main']['humidity']}%")
def main():
    key=get_key()
    while True:
        city=input("\nEnter city name (or 'q' to quit): ").strip()
        if city.lower()=="q":
            break
        if not city:
            continue
        try:
            if current_weather(city,key):
                forecast(city,key)
        except requests.RequestException as e:
            print("Network problem:",e)
main()
