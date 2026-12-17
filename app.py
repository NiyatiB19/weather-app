import streamlit as st
import requests
from dotenv import load_dotenv
import os #os is a module not a library

load_dotenv()

st.set_page_config(page_title='Weather App', page_icon='🌦️')

API_KEY = os.getenv("WEATHER_API_KEY")

st.title('Weather App 🌦️')

st.write('Enter city name and click the button to fetch Weather data')

city = st.text_input('Enter the city name').strip()

API_URL = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

if(st.button('Fetch Weather data')):
    response = requests.get(API_URL)
    if(response.status_code == 200):
        data = response.json()
        st.success('Weather data fetch successfully')
        # Fetch/Extract the Weather details in variables
        temperature = data['main']['temp']
        humidity = data['main']['humidity']
        wind_speed = data['wind']['speed']
        weather = data['weather'][0]['main']
        name = data['name']
        country = data['sys']['country']

        st.subheader(f'Weather for {name}, {country}')
        
        col1, col2, col3 = st.columns(3)
        col1.metric('Temperature', f'🌡️{temperature}°C')
        col2.metric('Humidity', f'💦{humidity}%')
        col3.metric('Wind Speed', f'🍃{wind_speed} m/s')
        col1.metric('Weather', f'⛅️{weather}')
        col2.metric('City', f'🏙️{name}')
        col3.metric('Country', f'📍{country}')

    else:
        st.error('Invalid City Name')

