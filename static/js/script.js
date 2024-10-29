const API_KEY = process.env.API_KEY; // You should replace this with your own API key

// Theme Toggle
const themeToggle = document.getElementById('themeToggle');
let isDark = false;

themeToggle.addEventListener('click', () => {
    isDark = !isDark;
    document.body.setAttribute('data-theme', isDark ? 'dark' : 'light');
    themeToggle.textContent = isDark ? '☀️' : '🌙';
});

// Weather Icons (SVG)
const weatherIcons = {
    Clear: `<svg viewBox="0 0 100 100" fill="currentColor">
        <circle cx="50" cy="50" r="20"/>
        <line x1="50" y1="20" x2="50" y2="10" stroke="currentColor" stroke-width="4" stroke-linecap="round"/>
        <line x1="50" y1="80" x2="50" y2="90" stroke="currentColor" stroke-width="4" stroke-linecap="round"/>
        <line x1="20" y1="50" x2="10" y2="50" stroke="currentColor" stroke-width="4" stroke-linecap="round"/>
        <line x1="80" y1="50" x2="90" y2="50" stroke="currentColor" stroke-width="4" stroke-linecap="round"/>
    </svg>`,
    Clouds: `<svg viewBox="0 0 100 100" fill="currentColor">
        <path d="M25,60 a20,20 0 1,1 50,0 a10,10 0 1,1 0,20 h-50 a10,10 0 1,1 0,-20"/>
    </svg>`,
    Rain: `<svg viewBox="0 0 100 100" fill="currentColor">
        <path d="M25,50 a20,20 0 1,1 50,0 a10,10 0 1,1 0,20 h-50 a10,10 0 1,1 0,-20"/>
        <line x1="30" y1="80" x2="25" y2="90" stroke="currentColor" stroke-width="2"/>
        <line x1="50" y1="80" x2="45" y2="90" stroke="currentColor" stroke-width="2"/>
        <line x1="70" y1="80" x2="65" y2="90" stroke="currentColor" stroke-width="2"/>
    </svg>`
};

async function getWeather() {
    const cityInput = document.getElementById('cityInput');
    const city = cityInput.value.trim();
    
    if (!city) return;

    const loading = document.getElementById('loading');
    const weatherCard = document.getElementById('weatherCard');
    
    loading.style.display = 'block';
    weatherCard.style.display = 'none';

    try {
        const response = await fetch(`/api/weather?city=${encodeURIComponent(city)}`);
        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || 'Could not fetch weather data');
        }

        // Update weather display
        document.getElementById('temperature').textContent = `${Math.round(data.temperature)}°C`;
        document.getElementById('description').textContent = data.description;
        document.getElementById('humidity').textContent = `${data.humidity}%`;
        document.getElementById('windSpeed').textContent = `${data.wind_speed} m/s`;

        // Set weather icon
        const weatherMain = data.main;
        const iconElement = document.getElementById('weatherIcon');
        iconElement.innerHTML = weatherIcons[weatherMain] || weatherIcons.Clear;

        // Show weather card with animation
        loading.style.display = 'none';
        weatherCard.style.display = 'block';
        weatherCard.classList.add('fade-in');

    } catch (error) {
        alert(`Error: ${error.message}`);
        loading.style.display = 'none';
    }
}

// Allow Enter key to trigger search
document.getElementById('cityInput').addEventListener('keypress', (e) => {
    if (e.key === 'Enter') {
        getWeather();
    }
});
