import collections
import requests

Location = collections.namedtuple('Location', 'city state country')
Weather = collections.namedtuple('Weather', 'location temp units condition')

def main():
    show_header()
    location_param = input("Where do you want the weather report (e.g. Portland, Us)? ")
    location = convert_plaintext_to_data(location_param)
    weather = call_weather_api(location)
    if weather:
        print(f'The weather in {get_location_name(weather.location)} is {weather.temp}F and {weather.condition}')

def show_header():
    print('----------------')
    print('   Weather App')
    print('----------------')

def convert_plaintext_to_data(plaintext: str):
    if not plaintext or not plaintext.strip():
        return None
    
    location_text = plaintext.lower().strip()
    location_array = plaintext.split(',')
    city='' 
    state=''
    country=''

    if len(location_array) == 1: 
        city = location_array[0].strip()
    elif len(location_array) == 2: 
        city = location_array[0].strip()
        country = location_array[1].strip()
    elif len(location_array) == 3: 
        city = location_array[0].strip()
        state = location_array[1].strip()
        country = location_array[2].strip()
    else: 
        return 
    
    return Location(city, state, country)

def call_weather_api(location):
    url = f"https://weather.talkpython.fm/api/weather?city={location.city}&units=imperial"
    
    if location.state:
        url += f'&state={location.state}'
    if location.country: 
        url += f'&country={location.country}'

    response = requests.get(url)

    if response.status_code in {400, 404, 500}:
        print(f'Error:  {response.text}.')
        return None
    
    data = response.json()
    weather = convert_api_data_to_weather(data)
    return weather

def convert_api_data_to_weather(data):
    temp = data.get('forecast').get('temp') 
    w = data.get('weather')
    condition = f'{w.get('category')} : {w.get('description').capitalize()}.'
    loc = data.get('location')
    return Weather(Location(loc.get('city'),loc.get('state'), loc.get('country')), temp, 'imperial', condition)

def get_location_name(location):
    if not location.state:
        return f'{location.city.capitalize()}, {location.country.upper()}'
    else:
        return f'{location.city.capitalize()}, {location.state.upper()}, {location.country.upper()}'

if __name__ == "__main__":
    main()