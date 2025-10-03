# Weather Forecast Web App with Telegram Bot

A modern web application that provides real-time weather updates for any city, integrated with a Telegram bot to deliver notifications directly to users.

## Features
- **Current Weather:** Live weather data including temperature, humidity, wind speed, and conditions.  
- **Forecast:** 5-day weather forecast for selected locations.  
- **Telegram Bot Integration:** Receive weather updates and alerts via a Telegram bot.  
- **Responsive Design:** Works seamlessly on desktop and mobile devices.  
- **Search Functionality:** Search for weather information by city name.  

## Tech Stack
- **Frontend:** HTML, CSS, JavaScript  
- **Backend:** Python (Flask) / Node.js (optional)  
- **API:** OpenWeatherMap API (or any weather API)  
- **Telegram Bot:** Python `python-telegram-bot` library or Node.js `node-telegram-bot-api`  

## Installation
1. **Clone the repository**  
   ```bash
   git clone https://github.com/your-username/weather-forecast-bot.git
   cd weather-forecast-bot
1.Install dependencies
For Python:

pip install -r requirements.txt


2.For Node.js:

npm install
3.Set environment variables

API_KEY = Your OpenWeatherMap API key

TELEGRAM_TOKEN = Your Telegram Bot token

4.Run the application
For Python Flask:

python app.py


5.For Node.js:

node index.js


Access the web app
Open http://localhost:5000 in your browser.

Use Telegram Bot
Search your bot on Telegram using the bot username and start sending commands like /weather <city> to get updates.
