
DROP TABLE IF EXISTS weather_history;
CREATE TABLE weather_history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    city TEXT NOT NULL,
    temperature REAL NOT NULL,
    description TEXT NOT NULL,
    humidity INTEGER NOT NULL,
    wind_speed REAL NOT NULL,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
);
