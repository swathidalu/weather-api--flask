function getWeather() {
    const city = document.getElementById('cityInput').value;
    const resultDiv = document.getElementById('weatherResult');

    if (!city) {
        alert("Please enter a city name");
        return;
    }

    // Calling your Flask API endpoint
    fetch(`/weather?city=${city}`)
        .then(response => response.json())
        .then(data => {
            if (data.error) {
                alert(data.error);
            } else {
                document.getElementById('resCity').innerText = data.city;
                document.getElementById('resDesc').innerText = data.description.toUpperCase();
                document.getElementById('resTemp').innerText = data.temperature;
                document.getElementById('resHum').innerText = data.humidity;
                resultDiv.style.display = 'block';
            }
        })
        .catch(err => console.error("Error fetching weather:", err));
}