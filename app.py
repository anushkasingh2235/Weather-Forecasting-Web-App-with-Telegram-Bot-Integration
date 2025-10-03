from flask import Flask, render_template, request, jsonify
import os
from datetime import datetime
import requests
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

# Configuration
WEATHER_API_KEY = os.getenv('WEATHER_API_KEY')
TG_API_KEY = os.getenv('TG_API_KEY')
WEATHER_API_URL = 'https://api.openweathermap.org/data/2.5/weather'


@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/weather', methods=['GET'])
def get_weather():
    city = request.args.get('city')
    if not city:
        return jsonify({'error': 'City parameter is required'}), 400

    try:
        # Get weather data from OpenWeatherMap API
        params = {
        "q": city,
        "appid": WEATHER_API_KEY,
        "units": "metric"  # For temperature in Celsius
    }
        response = requests.get(WEATHER_API_URL, params=params)
        data = response.json()

        if response.status_code != 200:
            return jsonify({'error': data.get('message', 'Failed to fetch weather data')}), response.status_code

        # Extract relevant weather data
        weather_data = {
            'temperature': data['main']['temp'],
            'description': data['weather'][0]['description'],
            'humidity': data['main']['humidity'],
            'wind_speed': data['wind']['speed'],
            'main': data['weather'][0]['main']
        }


        return jsonify(weather_data)

    except requests.RequestException as e:
        return jsonify({'error': f'Failed to fetch weather data: {str(e)}'}), 500
    except Exception as e:
        return jsonify({'error': f'Server error: {str(e)}'}), 500


def ensure_file_structure():
    """Ensure all necessary directories and files are in place"""
    # Create directories if they don't exist
    os.makedirs('static/css', exist_ok=True)
    os.makedirs('static/js', exist_ok=True)
    os.makedirs('templates', exist_ok=True)

    # Move files to correct locations if they exist in root
    file_mappings = {
        'style.css': 'static/css/style.css',
        'script.js': 'static/js/script.js',
        'index.html': 'templates/index.html'
    }

    for source, dest in file_mappings.items():
        if os.path.exists(source) and not os.path.exists(dest):
            os.rename(source, dest)
        elif not os.path.exists(dest) and not os.path.exists(source):
            print(f"Warning: {dest} is missing")

if __name__ == '__main__':
    # Ensure file structure is correct
    ensure_file_structure()
    app.run(debug=True, port=9898)
