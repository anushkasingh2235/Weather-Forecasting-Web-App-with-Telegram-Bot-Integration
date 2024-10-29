from flask import Flask, render_template, request, jsonify, g
import sqlite3
import os
from datetime import datetime
import requests

app = Flask(__name__)

# Configuration
DATABASE = 'weather_history.db'
WEATHER_API_KEY = '6d055e39ee237af35ca066f35474e9df'
WEATHER_API_URL = 'https://api.openweathermap.org/data/2.5/weather'

# Database initialization and helpers
def get_db():
    if 'db' not in g:
        g.db = sqlite3.connect(DATABASE)
        g.db.row_factory = sqlite3.Row
    return g.db

def close_db(e=None):
    db = g.pop('db', None)
    if db is not None:
        db.close()

def init_db():
    """Initialize the database and create tables"""
    try:
        db = sqlite3.connect(DATABASE)
        db.execute('''
            CREATE TABLE IF NOT EXISTS weather_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                city TEXT NOT NULL,
                temperature REAL NOT NULL,
                description TEXT NOT NULL,
                humidity INTEGER NOT NULL,
                wind_speed REAL NOT NULL,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        db.commit()
        db.close()
        print("Database initialized successfully")
    except Exception as e:
        print(f"Error initializing database: {e}")

# Initialize database
init_db()

# Register database close function
app.teardown_appcontext(close_db)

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
            'q': city,
            'appid': WEATHER_API_KEY,
            'units': 'metric'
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

        # Store in database
        db = get_db()
        db.execute('''
            INSERT INTO weather_history 
            (city, temperature, description, humidity, wind_speed)
            VALUES (?, ?, ?, ?, ?)
        ''', (city, weather_data['temperature'], weather_data['description'],
              weather_data['humidity'], weather_data['wind_speed']))
        db.commit()

        return jsonify(weather_data)

    except requests.RequestException as e:
        return jsonify({'error': f'Failed to fetch weather data: {str(e)}'}), 500
    except Exception as e:
        return jsonify({'error': f'Server error: {str(e)}'}), 500

@app.route('/api/history', methods=['GET'])
def get_history():
    try:
        db = get_db()
        cursor = db.execute('''
            SELECT city, temperature, description, humidity, wind_speed, timestamp
            FROM weather_history
            ORDER BY timestamp DESC
            LIMIT 10
        ''')
        history = [dict(row) for row in cursor.fetchall()]
        return jsonify(history)
    except Exception as e:
        return jsonify({'error': f'Failed to fetch history: {str(e)}'}), 500

@app.route('/api/clear-history', methods=['POST'])
def clear_history():
    try:
        db = get_db()
        db.execute('DELETE FROM weather_history')
        db.commit()
        return jsonify({'message': 'History cleared successfully'})
    except Exception as e:
        return jsonify({'error': f'Failed to clear history: {str(e)}'}), 500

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
    
    # Initialize database if it doesn't exist
    if not os.path.exists(DATABASE):
        init_db()
    
    app.run(debug=True)
