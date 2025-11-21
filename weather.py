import requests
from datetime import datetime
def get_weather():
    try:
        while(True):
            city_name=input("Want to know if you need an umbrella or sunglasses?\nType a city:")
            response=requests.get(f"https://api.openweathermap.org/data/2.5/weather?q={city_name}&appid=a32803ff6854bc236cba5eb083c5bf00")
            if(response.status_code==200):
                user_choice=input("\nBefore we check the weather, do you want the temperature in °C or °F?")
                if(user_choice.lower()=="celsius"):
                    unit="metric"
                elif(user_choice.lower()=="fahrenheit"):
                    unit="imperial"
                else:
                    unit="metric"
                response2=requests.get(f"https://api.openweathermap.org/data/2.5/weather?q={city_name}&appid=a32803ff6854bc236cba5eb083c5bf00&units={unit}")
                data=response2.json()
                cityname=data["name"]
                country=data["sys"]["country"]
                temperature=data["main"]["temp"]
                humidity=data["main"]["humidity"]
                condition=data["weather"][0]["description"]
                pressure=data["main"]["pressure"]
                feels=data["main"]["feels_like"]
                speed=data["wind"]["speed"]
                now= datetime.now()
                if condition in ["Rain", "light rain"]:
                    note="Soft raindrops, perfect for listening by the window."
                elif condition in ["Rain", "moderate rain"]:
                    note="Might be a good day for indoor plans and warm drinks"
                elif condition in ["Clouds", "scattered clouds", "broken clouds", "overcast clouds"]:
                    note="The sky's wearing a grey blanket—feels like a cozy day indoors! "
                elif condition in ["Clear","clear sky", "sunny"]:
                    note="It's a bright and beautiful day out there! Don’t forget your sunglasses."
                    if(feels>=35):
                        mnote="AC or a shady tree—your best friends today!"
                        print(mnote)
                elif condition in ["Thunderstorm", "thunderstorm with rain"]:
                   note="Nature’s putting on a loud show today—watch from a distance!"
                elif condition in ["Snow", "light snow", "sleet"]:
                   note="Flakes are falling! Time to build a snowman? "
                   if(feels<5):
                    mnote="Icy air and cold hands! Layer up and stay warm"
                    print(mnote)
                elif condition in ["Mist", "Fog", "Haze", "Smoke", "Dust"]:
                   note="A dreamy mist has settled in. Drive slowly and stay alert."
                print(f"\n_______________________Weather Report for {cityname}________________________")
                print(f"\nDate: {now.strftime('%d %B %Y')}")
                print(f"Time: {now.strftime('%I:%M %p')}")
                if(user_choice.lower()=="celsius"):
                    print(f"\nTemperature:{temperature}{chr(176)}C (Feels like {feels}{chr(176)}C)")
                if(user_choice.lower()=="fahrenheit"):
                    print(f"\nTemperature:{temperature}{chr(176)}F (Feels like {feels}{chr(176)}F)")
                print(f"Condition:{condition}")
                print(f"Humidity:{humidity}%")
                print(f"Wind:{speed} m/s")
                print(f"Pressure:{pressure} hPa")
                print(f"\nNote:{note}")
                next=input("\nWant to explore the weather in a different place? Just say yes or no!")
                if next.lower()=="yes":
                    continue
                if (next.lower()=="no") or (next.lower()=="exit"):
                    print("\nThank You! for using the weather App")
                print("________________________________________________________________________")
                break
            else:
                print("\nOops! city is not found. Please Try again\n")
    except requests.exceptions.RequestException as e:
        print("Ooops! Network Issue.Please check Your Network connection")
get_weather()
