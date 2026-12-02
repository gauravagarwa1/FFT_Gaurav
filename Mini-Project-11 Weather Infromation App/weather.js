const API_KEY = "YOUR_OPENWEATHERMAP_API_KEY";

function getWeather() {
    const cityInput = document.getElementById("city");
    const error = document.getElementById("error");
    const loading = document.getElementById("loading");
    const city = cityInput.value.trim();

    if (!city) {
        error.textContent = "Please enter a city name.";
        return;
    }

    if (API_KEY === "YOUR_OPENWEATHERMAP_API_KEY" || !API_KEY) {
        error.textContent = "Add your OpenWeatherMap API key in weather.js to enable live weather lookup.";
        return;
    }

    loading.textContent = "Loading...";
    error.textContent = "";

    const url = `https://api.openweathermap.org/data/2.5/weather?q=${encodeURIComponent(city)}&appid=${API_KEY}&units=metric`;

    fetch(url)
        .then((response) => {
            if (!response.ok) {
                throw new Error(response.status === 404 ? "City not found" : "Weather service request failed");
            }
            return response.json();
        })
        .then((data) => {
            document.getElementById("cityName").textContent = data.name;
            document.getElementById("temperature").textContent = `Temperature: ${data.main.temp} °C`;
            document.getElementById("humidity").textContent = `Humidity: ${data.main.humidity}%`;
            document.getElementById("wind").textContent = `Wind Speed: ${data.wind.speed} m/s`;
            document.getElementById("condition").textContent = `Condition: ${data.weather[0].description}`;

            const icon = data.weather[0].icon;
            document.getElementById("weatherIcon").src = `https://openweathermap.org/img/wn/${icon}@2x.png`;
            document.getElementById("weatherIcon").alt = data.weather[0].description;
            loading.textContent = "";
        })
        .catch((error) => {
            loading.textContent = "";
            document.getElementById("error").textContent =
                error.message === "City not found"
                    ? "City not found. Please try again."
                    : "Unable to load weather. Check your API key and connection.";
            console.error(error);
        });
}
