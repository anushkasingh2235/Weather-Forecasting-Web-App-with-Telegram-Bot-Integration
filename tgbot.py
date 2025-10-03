import os
from datetime import datetime
import time
import requests
from dotenv import load_dotenv
import threading

g_to_reply_list_lock = threading.Lock()

load_dotenv()

g_offset = None

file = open('last_update.txt', 'r')
offset_from_file = file.read()
if offset_from_file:
    g_offset = int(offset_from_file)
file.close()

g_to_reply_list = []
# Configuration
WEATHER_API_KEY = os.getenv('WEATHER_API_KEY')
TG_API_KEY = os.getenv('TG_API_KEY')


TG_BASE_URL = f'https://api.telegram.org/bot{TG_API_KEY}'


def get_updates(offset=None):
    url = f'{TG_BASE_URL}/getUpdates'
    if offset:
        url += f'?offset={offset}'
    response = requests.get(url)
    return response.json()


def get_text_from_updates():
    global g_offset, g_to_reply_list

    
        
    
    while True:
        try:
            data = get_updates(g_offset)
            length = len(data["result"])
            city = ""
            chat_id = ""
            for i in range(length):
                try:
                    if data["result"][i]["message"]["text"]:
                        city = data["result"][i]["message"]["text"]
                        chat_id = data["result"][i]["message"]["from"]["id"]
                except:
                    try:
                        if data["result"][i]["edited_message"]["text"]:
                            city = data["result"][i]["edited_message"]["text"]
                            chat_id = data["result"][i]["edited_message"]["from"]["id"]
                    except:
                        print("key error")
                if city:
                    g_to_reply_list_lock.acquire()  # lock
                    
                    g_to_reply_list.append((chat_id,city)) # Critical section
                    g_offset = data["result"][i]["update_id"] + 1
                    
                    g_to_reply_list_lock.release()  # unlock    
            
            file = open('last_update.txt', 'w')
            file.write(str(g_offset))
            file.close()
            time.sleep(1)
        except:
            print("some error")            
    # with open('last_update.txt', 'w') as f:
    #     f.write(str(g_offset))


def send_message(chat_id, text):
    url = f'{TG_BASE_URL}/sendMessage'
    response = requests.post(url, json={'chat_id': chat_id, 'text': text})
    return response.json()

# send_message(g_to_reply_list[2][0], "hehe")
def send_message_to_all():
    global g_to_reply_list, g_to_reply_list_lock
    while len(g_to_reply_list) > 0:
        g_to_reply_list_lock.acquire()  # lock
        city_name = g_to_reply_list[0][1]
        chat_id = g_to_reply_list[0][0]
        
        response = requests.get(f"http://127.0.0.1:9898/api/weather?city={city_name}")  
        if response.status_code == 200:
            data = response.json()
            temperature = data["temperature"]
            description = data["description"]
            humidity = data["humidity"]
            wind_speed = data["wind_speed"]
            send_message(chat_id, f"Temperature: {temperature}°C\nDescription: {description}\nHumidity: {humidity}%\nWind Speed: {wind_speed} m/s")
        else:
            send_message(chat_id, "Failed to fetch weather data, check your city name")
        g_to_reply_list.pop(0)
        
        g_to_reply_list_lock.release()  # unlock

# get_text_from_updates()
# print(g_to_reply_list)
#############################################################################################
get_updates_thread = threading.Thread(target=get_text_from_updates, daemon=True)
get_updates_thread.start()

while True:
    print(f"Current queue: {g_to_reply_list}")
    if len(g_to_reply_list) > 0:
        send_message_to_all()
    else:
        time.sleep(1)



